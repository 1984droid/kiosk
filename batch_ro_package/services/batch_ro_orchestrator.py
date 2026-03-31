# app/services/batch_ro_orchestrator.py
"""
Core business logic for batch RO synchronization.
Orchestrates Excede and AutoIntegrate operations.
"""
from __future__ import annotations

import logging
from typing import Any

from app.infrastructure.excede_client import ExcedeGateway
from app.services.statement_service import StatementService
from app.services.autointegrate_service import AutoIntegrateService
from app.services.job_manager import JobManager
from app.core.customer_whitelist import CustomerWhitelist
from app.schemas.batch_ro import (
    BatchROConfig,
    ExcedeInvoiceInfo,
    AIRepairOrderInfo,
    InvoiceReconciliation,
    InvoiceStatus,
    ROAction,
    CustomerReconciliation,
)

logger = logging.getLogger(__name__)


class BatchROOrchestrator:
    """Orchestrates batch RO operations between Excede and AutoIntegrate."""

    def __init__(
        self,
        excede_gateway: ExcedeGateway,
        statement_service: StatementService,
        ai_service: AutoIntegrateService,
        job_manager: JobManager,
        whitelist: CustomerWhitelist = None,
    ):
        self.excede = excede_gateway
        self.statement = statement_service
        self.ai = ai_service
        self.jobs = job_manager
        self.whitelist = whitelist or CustomerWhitelist.instance()

    def sync_customers(
        self,
        customer_ids: list[str],
        config: BatchROConfig,
        job_id: str,
        dry_run: bool = False,
    ) -> dict[str, Any]:
        """
        Sync invoices for multiple customers.

        For each customer:
        1. Get invoices owed from Excede
        2. Check status in AutoIntegrate
        3. Upload missing invoices (if not dry_run)
        4. Cancel extra ROs (if not dry_run)
        """
        results = {
            "customers": [],
            "summary": {
                "total_customers": len(customer_ids),
                "total_invoices": 0,
                "uploaded": 0,
                "cancelled": 0,
                "skipped": 0,
                "errors": 0,
            },
        }

        for idx, customer_id in enumerate(customer_ids, 1):
            self.jobs.log(job_id, "INFO", f"Processing customer {customer_id} ({idx}/{len(customer_ids)})")
            self.jobs.update_progress(job_id, processed=idx)

            # Check if customer is whitelisted
            if not self.whitelist.is_enabled(customer_id):
                self.jobs.log(
                    job_id,
                    "INFO",
                    f"Customer {customer_id} not in whitelist - skipping"
                )
                continue

            try:
                # Reconcile this customer
                reconciliation = self.reconcile_customer(customer_id, config)
                results["customers"].append(reconciliation)

                # Update summary
                results["summary"]["total_invoices"] += reconciliation.total_invoices
                results["summary"]["uploaded"] += reconciliation.needs_upload
                results["summary"]["cancelled"] += reconciliation.needs_cancel
                results["summary"]["skipped"] += reconciliation.ok_count
                results["summary"]["errors"] += reconciliation.error_count

                if not dry_run:
                    # Execute actions
                    for inv in reconciliation.invoices:
                        if inv.action == ROAction.UPLOAD:
                            try:
                                self._upload_invoice(inv, config, job_id)
                                self.jobs.update_progress(job_id, succeeded=results["summary"]["uploaded"])
                            except Exception as e:
                                self.jobs.log(job_id, "ERROR", f"Failed to upload {inv.invoice_id}: {e}")
                                self.jobs.update_progress(job_id, failed=results["summary"]["errors"] + 1)

                        elif inv.action == ROAction.CANCEL:
                            try:
                                self._cancel_ro(inv, config, job_id)
                                self.jobs.update_progress(job_id, succeeded=results["summary"]["cancelled"])
                            except Exception as e:
                                self.jobs.log(job_id, "ERROR", f"Failed to cancel RO {inv.ai_info.ro_id}: {e}")
                                self.jobs.update_progress(job_id, failed=results["summary"]["errors"] + 1)

            except Exception as e:
                self.jobs.log(job_id, "ERROR", f"Failed to process customer {customer_id}: {e}")
                results["summary"]["errors"] += 1

        return results

    def reconcile_customer(
        self,
        customer_id: str,
        config: BatchROConfig,
    ) -> CustomerReconciliation:
        """
        Reconcile a single customer: compare Excede invoices vs AI repair orders.

        Returns reconciliation showing what actions are needed.
        """
        # Get invoices owed from Excede
        total_balance, excede_invoices = self.statement.get_customer_invoices_owed(customer_id)

        # Get AI client ID for this Excede customer
        # First try config (for backwards compatibility), then try whitelist
        ai_client_id = None
        if config.customer_client_map and customer_id in config.customer_client_map:
            ai_client_id = config.customer_client_map.get(customer_id)
            logger.info(f"Using customer_client_map from config: {customer_id} -> {ai_client_id}")
        else:
            # Use mapping from whitelist
            ai_client_id = self.whitelist.get_client_id(customer_id)
            logger.info(f"Using customer_client_map from whitelist: {customer_id} -> {ai_client_id}")

        if ai_client_id is None:
            logger.error(f"No AI client mapping found for customer {customer_id} - cannot reconcile without mapping!")
            # Return reconciliation showing only Excede invoices (all need upload, no cancellations)
            reconciliations: list[InvoiceReconciliation] = []
            for excede_inv in excede_invoices:
                reconciliations.append(InvoiceReconciliation(
                    invoice_id=excede_inv.invoice_id,
                    excede_info=excede_inv,
                    ai_info=None,
                    status=InvoiceStatus.NOT_IN_AI,
                    action=ROAction.UPLOAD,
                    reason="Not found in AutoIntegrate (no client mapping configured)",
                ))

            counts = {
                "needs_upload": len(excede_invoices),
                "needs_cancel": 0,
                "ok": 0,
                "error": 0,
            }

            return CustomerReconciliation(
                customer_id=customer_id,
                total_invoices=len(reconciliations),
                needs_upload=counts["needs_upload"],
                needs_cancel=counts["needs_cancel"],
                ok_count=counts["ok"],
                error_count=counts["error"],
                invoices=reconciliations,
                debug_info={
                    "ai_client_id_mapped": None,
                    "customer_client_map": config.customer_client_map,
                    "total_ros_fetched": 0,
                    "ros_after_filtering": 0,
                    "ros_skipped": 0,
                    "error": "No AI client mapping found for this customer"
                }
            )

        # Build lookup: invoice_number -> AI RO (ONLY for this customer)
        # Search for each invoice individually and use search results directly (fast!)
        ai_by_invoice = {}
        found_count = 0

        logger.info(f"Searching for {len(excede_invoices)} invoices in AutoIntegrate...")

        for excede_inv in excede_invoices:
            inv_num = excede_inv.invoice_id

            # Search for ROs with this invoice number
            search_results = self.ai.search_ros_by_invoice(inv_num)

            if search_results:
                # Use search results directly - they have all fields we need
                # Store the roId as _ro_id for consistency
                for ro in search_results:
                    ro_id = ro.get("roId") or ro.get("id")
                    if ro_id:
                        ro["_ro_id"] = ro_id
                        # Add createdDateTime if missing (use submittedDate as fallback)
                        if not ro.get("createdDateTime"):
                            ro["createdDateTime"] = ro.get("submittedDate")

                ai_by_invoice[inv_num] = search_results
                found_count += len(search_results)
                logger.debug(f"✓ Found {len(search_results)} RO(s) for invoice {inv_num}")

        logger.info(f"Found {found_count} ROs across {len(excede_invoices)} invoices")

        # Reconcile each Excede invoice
        reconciliations: list[InvoiceReconciliation] = []
        for excede_inv in excede_invoices:
            recon = self._reconcile_invoice(excede_inv, ai_by_invoice.get(excede_inv.invoice_id, []))
            reconciliations.append(recon)

        # Find ROs that need cancellation (not in Excede statement)
        # This is now integrated into the sync process
        excede_invoice_ids = {inv.invoice_id for inv in excede_invoices}
        logger.info(f"Finding cancellation candidates for customer {customer_id}")
        logger.info(f"Excede has {len(excede_invoice_ids)} invoices: {excede_invoice_ids}")
        cancellation_candidates = self._find_ros_to_cancel(customer_id, config, excede_invoice_ids)
        if cancellation_candidates:
            logger.info(f"Found {len(cancellation_candidates)} ROs to cancel")
            reconciliations.extend(cancellation_candidates)
        else:
            logger.info(f"No ROs found that need cancellation")

        # Calculate counts
        counts = {
            "needs_upload": sum(1 for r in reconciliations if r.action == ROAction.UPLOAD),
            "needs_cancel": sum(1 for r in reconciliations if r.action == ROAction.CANCEL),
            "ok": sum(1 for r in reconciliations if r.action == ROAction.SKIP),
            "error": sum(1 for r in reconciliations if r.action == ROAction.ERROR),
        }

        return CustomerReconciliation(
            customer_id=customer_id,
            total_invoices=len(reconciliations),
            needs_upload=counts["needs_upload"],
            needs_cancel=counts["needs_cancel"],
            ok_count=counts["ok"],
            error_count=counts["error"],
            invoices=reconciliations,
            debug_info={
                "ai_client_id_mapped": ai_client_id,
                "customer_client_map": config.customer_client_map,
                "total_ros_found": found_count,
                "invoices_searched": len(excede_invoices),
            }
        )

    def _find_ros_to_cancel(
        self,
        customer_id: str,
        config: BatchROConfig,
        excede_invoice_ids: set[str],
    ) -> list[InvoiceReconciliation]:
        """
        Internal method to find ROs that need cancellation during sync.

        Args:
            customer_id: Excede customer ID
            config: Configuration with fleet_id
            excede_invoice_ids: Set of invoice IDs from Excede statement

        Returns:
            List of ROs that need cancellation
        """
        # Get client name for filtering
        client_name = self.whitelist.get_client_name(customer_id)
        if not client_name:
            logger.warning(f"No client name mapping found for customer {customer_id}, skipping cancellation search")
            return []

        logger.info(f"Searching for ROs with client name '{client_name}'")

        # Search for ROs with both statuses:
        # - Status 2 (Awaiting Fleet Approval): Can auto-cancel if not in Excede
        # - Status 13 (Requires Attention): Find but mark for manual review (don't auto-cancel)
        cancellation_candidates = []

        for status_id in [2, 13]:  # Awaiting Fleet Approval, Requires Attention
            status_name = "Awaiting Fleet Approval" if status_id == 2 else "Requires Attention"
            logger.info(f"Searching ROs with status {status_id} ({status_name})...")

            ros = self.ai.list_repair_orders(
                fleet_id=config.fleet_id,
                page_size=50,
                max_pages=20,  # Limit to prevent timeout
                status=status_id
            )
            logger.info(f"Found {len(ros)} ROs with status {status_id}")

            for ro in ros:
                # Filter by client name
                ro_client = ro.get("client")
                if ro_client != client_name:
                    logger.debug(f"Skipping RO - client '{ro_client}' != '{client_name}'")
                    continue

                inv_num = ro.get("invoiceNumber")
                if not inv_num:
                    logger.debug(f"Skipping RO - no invoice number")
                    continue

                logger.debug(f"Checking RO with invoice {inv_num} - in Excede: {inv_num in excede_invoice_ids}")

                # If this invoice is NOT in Excede statement, it's a cancellation candidate
                if inv_num not in excede_invoice_ids:
                    # Auto-cancel both Status 2 (Awaiting Fleet Approval) and Status 13 (Requires Attention)
                    # If it's paid, it's paid - cancel it
                    if status_id == 2:
                        reason = "Not in Excede statement (likely paid by CC)"
                    else:  # status_id == 13
                        reason = "Not in Excede statement (Status 13 - likely paid by CC or disputed)"

                    logger.info(f"Found cancellation candidate (Status {status_id}): {inv_num}")

                    # Store RO ID
                    ro_id = ro.get("roId") or ro.get("id")
                    if ro_id:
                        ro["_ro_id"] = ro_id

                    # Extract fields
                    vin = ro.get("vin")
                    payable_amount = ro.get("payableAmount")

                    cancellation_candidates.append(InvoiceReconciliation(
                        invoice_id=inv_num,
                        excede_info=None,
                        ai_info=AIRepairOrderInfo(
                            ro_id=ro_id,
                            invoice_number=inv_num,
                            status=ro.get("status"),
                            status_name=ro.get("statusName"),
                            vin=vin,
                            payable_amount=payable_amount,
                            created_at=ro.get("submittedDate") or ro.get("createdDateTime"),
                        ),
                        status=InvoiceStatus.NEEDS_CANCEL,
                        action=ROAction.CANCEL,
                        reason=reason,
                    ))

        logger.info(f"Found {len(cancellation_candidates)} ROs that can be auto-cancelled")
        return cancellation_candidates

    def find_cancellation_candidates(
        self,
        customer_id: str,
        config: BatchROConfig,
    ) -> list[InvoiceReconciliation]:
        """
        Find ROs in AutoIntegrate that should be cancelled (paid by CC, not in Excede statement).

        This is a separate operation from reconciliation because it's slow (fetches all ROs by status).
        Run this on a daily schedule, not in real-time.

        Args:
            customer_id: Excede customer ID
            config: Configuration with fleet_id

        Returns:
            List of ROs that need cancellation
        """
        logger.info(f"Finding cancellation candidates for customer {customer_id}")

        # Get Excede invoices
        _, excede_invoices = self.statement.get_customer_invoices_owed(customer_id)
        excede_invoice_ids = {inv.invoice_id for inv in excede_invoices}
        logger.info(f"Customer has {len(excede_invoice_ids)} invoices in Excede")

        # Get client name for filtering
        client_name = self.whitelist.get_client_name(customer_id)
        if not client_name:
            logger.error(f"No client name mapping found for customer {customer_id}")
            return []

        logger.info(f"Searching for ROs with client name '{client_name}'")

        # Search for ROs with both statuses:
        # - Status 2 (Awaiting Fleet Approval): Can auto-cancel if not in Excede
        # - Status 13 (Requires Attention): Find but mark for manual review (don't auto-cancel)
        cancellation_candidates = []

        matched_count = 0
        not_in_excede_count = 0
        status_2_count = 0
        status_13_count = 0

        for status_id in [2, 13]:  # Awaiting Fleet Approval, Requires Attention
            status_name = "Awaiting Fleet Approval" if status_id == 2 else "Requires Attention"
            logger.info(f"Searching ROs with status {status_id} ({status_name})...")

            ros = self.ai.list_repair_orders(
                fleet_id=config.fleet_id,
                page_size=50,
                max_pages=20,  # Limit to prevent timeout
                status=status_id
            )
            logger.info(f"Found {len(ros)} ROs with status {status_id}")

            for ro in ros:
                # Filter by client name
                ro_client = ro.get("client")
                if ro_client != client_name:
                    logger.debug(f"Skipping RO - client '{ro_client}' != '{client_name}'")
                    continue

                matched_count += 1
                inv_num = ro.get("invoiceNumber")
                if not inv_num:
                    logger.debug(f"Skipping RO - no invoice number")
                    continue

                # If this invoice is NOT in Excede statement, it's a cancellation candidate
                if inv_num not in excede_invoice_ids:
                    not_in_excede_count += 1

                    # Track which status
                    if status_id == 2:
                        status_2_count += 1
                        reason = "Not in Excede statement (likely paid by CC)"
                        logger.info(f"Found cancellation candidate (Status 2 - Awaiting Fleet Approval): {inv_num}")
                    else:  # status_id == 13
                        status_13_count += 1
                        reason = "Not in Excede statement (Status 13 - Requires Attention, may have dispute/issue)"
                        logger.warning(f"Found cancellation candidate (Status 13 - Requires Attention): {inv_num}")

                    # Store RO ID
                    ro_id = ro.get("roId") or ro.get("id")
                    if ro_id:
                        ro["_ro_id"] = ro_id

                    # Extract fields
                    vin = ro.get("vin")
                    payable_amount = ro.get("payableAmount")

                    cancellation_candidates.append(InvoiceReconciliation(
                        invoice_id=inv_num,
                        excede_info=None,
                        ai_info=AIRepairOrderInfo(
                            ro_id=ro_id,
                            invoice_number=inv_num,
                            status=ro.get("status"),
                            status_name=ro.get("statusName"),
                            vin=vin,
                            payable_amount=payable_amount,
                            created_at=ro.get("submittedDate") or ro.get("createdDateTime"),
                        ),
                        status=InvoiceStatus.NEEDS_CANCEL,
                        action=ROAction.CANCEL,
                        reason=reason,
                    ))
                else:
                    logger.debug(f"RO {inv_num} is in Excede statement - no cancellation needed")

        logger.info(f"Client name filter matched {matched_count} ROs")
        logger.info(f"Found {not_in_excede_count} ROs not in Excede statement")
        logger.info(f"  - Status 2 (Awaiting Fleet Approval): {status_2_count}")
        logger.info(f"  - Status 13 (Requires Attention): {status_13_count}")
        logger.info(f"Total cancellation candidates: {len(cancellation_candidates)}")

        logger.info(f"Found {len(cancellation_candidates)} cancellation candidates")
        return cancellation_candidates

    def _reconcile_invoice(
        self,
        excede_inv: ExcedeInvoiceInfo,
        ai_ros: list[dict],
    ) -> InvoiceReconciliation:
        """Reconcile a single invoice."""
        # No AI RO found -> needs upload
        if not ai_ros:
            return InvoiceReconciliation(
                invoice_id=excede_inv.invoice_id,
                excede_info=excede_inv,
                ai_info=None,
                status=InvoiceStatus.NOT_IN_AI,
                action=ROAction.UPLOAD,
                reason="Not found in AutoIntegrate",
            )

        # Check status of AI ROs
        # Priority: non-cancelled ROs first
        active_ros = [ro for ro in ai_ros if not self.ai.is_cancelled_status(ro)]

        if active_ros:
            # Found active RO
            ro = active_ros[0]
            status = ro.get("status")

            # Extract vehicle VIN (search results have it at top level, full ROs have it nested)
            vin = ro.get("vin")
            if not vin:
                vehicle = ro.get("vehicle") or {}
                vin = vehicle.get("vin") if isinstance(vehicle, dict) else None

            # Extract RO ID (stored from search result)
            ro_id = ro.get("_ro_id")

            # Extract payable amount (search results have it at top level, full ROs have it nested)
            payable_amount = ro.get("payableAmount")
            if payable_amount is None:
                totals = ro.get("totals") or {}
                payable_amount = totals.get("payableAmount") if isinstance(totals, dict) else None

            ai_info = AIRepairOrderInfo(
                ro_id=ro_id,
                invoice_number=excede_inv.invoice_id,
                status=status,
                status_name=ro.get("statusName"),
                vin=vin,
                payable_amount=payable_amount,
                created_at=ro.get("createdDateTime"),
            )

            if status == 2:
                # Awaiting approval -> OK, don't duplicate
                return InvoiceReconciliation(
                    invoice_id=excede_inv.invoice_id,
                    excede_info=excede_inv,
                    ai_info=ai_info,
                    status=InvoiceStatus.AWAITING_APPROVAL,
                    action=ROAction.SKIP,
                    reason="Already awaiting fleet approval in AutoIntegrate",
                )
            else:
                # Other status (approved, etc.) -> OK
                return InvoiceReconciliation(
                    invoice_id=excede_inv.invoice_id,
                    excede_info=excede_inv,
                    ai_info=ai_info,
                    status=InvoiceStatus.OK,
                    action=ROAction.SKIP,
                    reason="Already in AutoIntegrate with active status",
                )

        # Only cancelled ROs exist -> re-upload
        cancelled_ro = ai_ros[0]

        # Extract vehicle VIN (search results have it at top level, full ROs have it nested)
        vin = cancelled_ro.get("vin")
        if not vin:
            vehicle = cancelled_ro.get("vehicle") or {}
            vin = vehicle.get("vin") if isinstance(vehicle, dict) else None

        # Extract RO ID (stored from search result)
        ro_id = cancelled_ro.get("_ro_id")

        # Extract payable amount (search results have it at top level, full ROs have it nested)
        payable_amount = cancelled_ro.get("payableAmount")
        if payable_amount is None:
            totals = cancelled_ro.get("totals") or {}
            payable_amount = totals.get("payableAmount") if isinstance(totals, dict) else None

        return InvoiceReconciliation(
            invoice_id=excede_inv.invoice_id,
            excede_info=excede_inv,
            ai_info=AIRepairOrderInfo(
                ro_id=ro_id,
                invoice_number=excede_inv.invoice_id,
                status=cancelled_ro.get("status"),
                status_name=cancelled_ro.get("statusName"),
                vin=vin,
                payable_amount=payable_amount,
                created_at=cancelled_ro.get("createdDateTime"),
            ),
            status=InvoiceStatus.CANCELLED,
            action=ROAction.UPLOAD,
            reason="Existing RO is cancelled, needs re-upload",
        )

    def _upload_invoice(
        self,
        reconciliation: InvoiceReconciliation,
        config: BatchROConfig,
        job_id: str,
    ) -> int:
        """Upload invoice to AutoIntegrate. Returns RO ID."""
        invoice_id = reconciliation.invoice_id
        self.jobs.log(job_id, "INFO", f"Uploading invoice {invoice_id}")

        # Check if invoice already exists in AutoIntegrate
        # Only allow upload if: 1) doesn't exist, or 2) exists but is cancelled (status 13)
        self.jobs.log(job_id, "INFO", f"Checking if invoice '{invoice_id}' already exists in AutoIntegrate...")
        existing_ros = self.ai.search_ros_by_invoice(invoice_id)
        self.jobs.log(job_id, "DEBUG", f"Search returned {len(existing_ros) if existing_ros else 0} result(s)")

        if existing_ros:
            # Filter results to only include ROs that actually match this invoice number
            # (API sometimes returns unfiltered results)
            self.jobs.log(job_id, "DEBUG", f"Filtering {len(existing_ros)} RO(s) to find matches for invoice {invoice_id}")
            matching_ros = []
            for ro in existing_ros:
                ro_id = ro.get("roId") or ro.get("id")
                ro_invoice = ro.get("invoiceNumber") or ro.get("invoice") or ""
                status_id = ro.get("status") or ro.get("statusId")
                self.jobs.log(job_id, "DEBUG", f"  Checking RO {ro_id}: invoice='{ro_invoice}' vs target='{invoice_id}', status={status_id}")
                if ro_invoice.lower() == invoice_id.lower():
                    matching_ros.append(ro)
                    self.jobs.log(job_id, "DEBUG", f"    MATCH! Added to matching list")

            if not matching_ros:
                self.jobs.log(job_id, "INFO", f"Search returned {len(existing_ros)} RO(s) but none match invoice {invoice_id}. Proceeding with upload.")
            else:
                # Found matching RO(s) - check ALL of them, not just first
                self.jobs.log(job_id, "INFO", f"Found {len(matching_ros)} matching RO(s) for invoice {invoice_id}")

                # Check if ANY matching RO has a non-cancelled status
                non_cancelled_ros = [ro for ro in matching_ros if ro.get("status") != 17 and ro.get("statusId") != 17]

                if non_cancelled_ros:
                    # Found at least one non-cancelled RO - block upload
                    ro = non_cancelled_ros[0]
                    ro_id = ro.get("roId") or ro.get("id")
                    status_id = ro.get("status") or ro.get("statusId")
                    status_name = ro.get("statusName") or "Unknown"

                    self.jobs.log(
                        job_id,
                        "WARNING",
                        f"Invoice {invoice_id} already exists as RO {ro_id} with status {status_id} ({status_name}). Skipping upload to prevent duplicate."
                    )
                    raise ValueError(f"Invoice {invoice_id} already exists as RO {ro_id} with status '{status_name}'. Cannot upload duplicate.")
                else:
                    # All matching ROs are cancelled - allow re-upload
                    self.jobs.log(
                        job_id,
                        "INFO",
                        f"Invoice {invoice_id} has {len(matching_ros)} cancelled RO(s). Allowing re-upload."
                    )
        else:
            self.jobs.log(job_id, "INFO", f"Invoice {invoice_id} not found in AutoIntegrate, proceeding with upload")

        # Get full invoice data from Excede
        invoice_data = self.statement.get_full_invoice_data(invoice_id)

        headers = invoice_data["headers"]
        operations = invoice_data["operations"]
        items = invoice_data["items"]

        # Log raw data counts for debugging
        self.jobs.log(job_id, "INFO", f"Raw data from Excede: {len(headers)} headers, {len(operations)} operations, {len(items)} items")

        if not headers:
            raise ValueError(f"No headers found for invoice {invoice_id}")

        # Get vehicle info
        first_header = headers[0]
        vin = getattr(first_header, "vin", None)
        vin_last8 = vin[-8:] if vin and len(vin) >= 8 else None

        vehicle = self.ai.lookup_vehicle(config.fleet_id, vin_last8, vin)
        if not vehicle:
            raise ValueError(f"Vehicle not found for VIN {vin}")

        vehicle_id = vehicle["id"]
        vehicle_vin = vehicle["vin"]

        # Build workorder payload
        workorder = self.ai.build_workorder_from_headers(headers, config, vehicle_id, vehicle_vin)

        # Create RO
        ro_id = self.ai.create_repair_order(workorder)
        self.jobs.log(job_id, "INFO", f"Created RO {ro_id} for invoice {invoice_id}")

        # Get customer ID from Excede header (cus_id field)
        customer_id = None
        if first_header:
            customer_id = getattr(first_header, "cus_id", None)
            if customer_id and not isinstance(customer_id, type(None)):
                from excede_sdk.excede_api_client.types import Unset
                if not isinstance(customer_id, Unset):
                    self.jobs.log(job_id, "INFO", f"Using customer ID from Excede: {customer_id}")
                else:
                    customer_id = None

        # Build and post items
        items_payload = self.ai.build_items_from_excede_data(headers, operations, items, config, customer_id)

        # Log payload summary for debugging
        parts_count = len(items_payload.get("parts", []))
        labors_count = len(items_payload.get("labors", []))
        fees_count = len(items_payload.get("fees", []))
        self.jobs.log(job_id, "INFO", f"Items payload: {parts_count} parts, {labors_count} labors, {fees_count} fees")

        # Post parts, labor, fees in batches (AutoIntegrate has limits on request size)
        if items_payload.get("parts") or items_payload.get("labors") or items_payload.get("fees"):
            parts = items_payload.get("parts", [])
            labors = items_payload.get("labors", [])
            fees = items_payload.get("fees", [])

            # Post in batches of 100 items per request
            batch_size = 100
            all_items = parts + labors + fees
            total_items = len(all_items)

            if total_items > batch_size:
                self.jobs.log(job_id, "INFO", f"Posting {total_items} items in batches of {batch_size}")

                # Split items back into their types for each batch
                parts_per_batch = max(1, int(len(parts) / (total_items / batch_size)))
                labors_per_batch = max(1, int(len(labors) / (total_items / batch_size)))
                fees_per_batch = max(1, int(len(fees) / (total_items / batch_size)))

                batch_num = 0
                parts_offset = 0
                labors_offset = 0
                fees_offset = 0

                while parts_offset < len(parts) or labors_offset < len(labors) or fees_offset < len(fees):
                    batch_num += 1
                    batch_payload = {
                        "parts": parts[parts_offset:parts_offset + parts_per_batch],
                        "labors": labors[labors_offset:labors_offset + labors_per_batch],
                        "fees": fees[fees_offset:fees_offset + fees_per_batch],
                    }

                    batch_total = len(batch_payload["parts"]) + len(batch_payload["labors"]) + len(batch_payload["fees"])
                    self.jobs.log(job_id, "INFO", f"Posting batch {batch_num}: {len(batch_payload['parts'])} parts, {len(batch_payload['labors'])} labors, {len(batch_payload['fees'])} fees")

                    post_result = self.ai.post_items(ro_id, batch_payload)
                    if post_result.get("error"):
                        self.jobs.log(job_id, "WARNING", f"RO {ro_id} batch {batch_num}: Items post had issues: {post_result.get('error')}")

                    parts_offset += parts_per_batch
                    labors_offset += labors_per_batch
                    fees_offset += fees_per_batch
            else:
                # Post all at once if small enough
                post_result = self.ai.post_items(ro_id, items_payload)
                if post_result.get("error"):
                    self.jobs.log(job_id, "WARNING", f"RO {ro_id}: Items post had issues: {post_result.get('error')}")
                    # Log first item of each type for debugging
                    if items_payload.get("parts"):
                        self.jobs.log(job_id, "INFO", f"First part: {items_payload['parts'][0]}")
                    if items_payload.get("labors"):
                        self.jobs.log(job_id, "INFO", f"First labor: {items_payload['labors'][0]}")
                    if items_payload.get("fees"):
                        self.jobs.log(job_id, "INFO", f"First fee: {items_payload['fees'][0]}")

        # Post notes (conditions/corrections from operations)
        notes = []
        for op in operations:
            condition = getattr(op, "condition", "")
            correction = getattr(op, "correction", "")
            if condition or correction:
                note_text = " - ".join(filter(None, [condition, correction]))
                if note_text:
                    notes.append({"text": note_text})

        if notes:
            self.ai.post_notes(ro_id, notes)

        # Submit to fleet if configured
        if config.submit_to_fleet:
            # Use tax amount from Excede
            tax_amount = items_payload.get("tax_amount", 0.0)
            taxes = [{"type": 1, "amount": tax_amount}]
            self.jobs.log(job_id, "INFO", f"Submitting with tax amount: ${tax_amount}")
            submit_result = self.ai.submit_to_fleet(ro_id, taxes)
            if submit_result.get("success"):
                self.jobs.log(job_id, "INFO", f"RO {ro_id} submitted to fleet")
            else:
                error_msg = f"RO {ro_id} submit failed: {submit_result}"
                self.jobs.log(job_id, "ERROR", error_msg)
                raise RuntimeError(error_msg)

        return ro_id

    def _cancel_ro(
        self,
        reconciliation: InvoiceReconciliation,
        config: BatchROConfig,
        job_id: str,
    ) -> None:
        """Cancel RO in AutoIntegrate."""
        ro_id = reconciliation.ai_info.ro_id if reconciliation.ai_info else None
        if not ro_id:
            raise ValueError("Cannot cancel RO without RO ID")

        self.jobs.log(job_id, "INFO", f"Cancelling RO {ro_id} (invoice {reconciliation.invoice_id})")

        result = self.ai.cancel_repair_order(ro_id, reconciliation.reason, reason_id=6)

        if result.get("success"):
            self.jobs.log(job_id, "INFO", f"RO {ro_id} cancelled successfully")
        else:
            raise RuntimeError(f"Failed to cancel RO {ro_id}: {result}")
