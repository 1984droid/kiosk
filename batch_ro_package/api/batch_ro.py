# app/api/v1/batch_ro.py
"""
Batch RO API endpoints for synchronizing Excede invoices with AutoIntegrate.
"""
from __future__ import annotations

import logging
from datetime import datetime
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query

from app.deps import get_excede_gateway
from app.infrastructure.excede_client import ExcedeGateway
from app.services.statement_service import StatementService
from app.services.autointegrate_service import AutoIntegrateService
from app.services.batch_ro_orchestrator import BatchROOrchestrator
from app.services.job_manager import JobManager
from app.infrastructure.autointegrate_client import AutoIntegrateClient
from app.core.customer_whitelist import CustomerWhitelist
from app.schemas.batch_ro import (
    GetCustomerInvoicesResponse,
    SyncCustomersRequest,
    StartJobResponse,
    JobInfo,
    JobLogEntry,
    JobResult,
    JobStatus,
    JobType,
    CustomerReconciliation,
    InvoiceReconciliation,
    CancelROsRequest,
    CancelDuplicatesRequest,
    UploadInvoicesRequest,
    BatchROConfig,
    CustomerWhitelistResponse,
    UpdateWhitelistRequest,
    AddCustomerRequest,
    RemoveCustomerRequest,
)

logger = logging.getLogger(__name__)
router = APIRouter()


# ============================================================================
# Dependency Injection
# ============================================================================

def get_ai_client() -> AutoIntegrateClient:
    """Get AutoIntegrate client (creates new instance each time)."""
    return AutoIntegrateClient()


def get_statement_service(
    excede: ExcedeGateway = Depends(get_excede_gateway),
) -> StatementService:
    """Get statement service."""
    return StatementService(excede)


def get_ai_service(
    client: AutoIntegrateClient = Depends(get_ai_client),
) -> AutoIntegrateService:
    """Get AutoIntegrate service."""
    return AutoIntegrateService(client)


def get_job_manager() -> JobManager:
    """Get job manager (singleton)."""
    return JobManager.instance()


def get_whitelist() -> CustomerWhitelist:
    """Get customer whitelist (singleton)."""
    return CustomerWhitelist.instance()


def get_orchestrator(
    excede: ExcedeGateway = Depends(get_excede_gateway),
    statement: StatementService = Depends(get_statement_service),
    ai: AutoIntegrateService = Depends(get_ai_service),
    jobs: JobManager = Depends(get_job_manager),
    whitelist: CustomerWhitelist = Depends(get_whitelist),
) -> BatchROOrchestrator:
    """Get batch RO orchestrator."""
    return BatchROOrchestrator(excede, statement, ai, jobs, whitelist)


# ============================================================================
# Customer Whitelist Management
# ============================================================================

@router.get("/whitelist", response_model=CustomerWhitelistResponse)
async def get_customer_whitelist(
    whitelist: CustomerWhitelist = Depends(get_whitelist),
):
    """
    Get the list of customers enabled for AutoIntegrate sync.

    Only customers in the whitelist will be processed during sync operations.
    This prevents syncing one-off customers that don't use AI for invoicing.
    """
    customer_ids = whitelist.get_all()
    mappings = whitelist.get_all_mappings()
    return {
        "customer_ids": customer_ids,
        "count": len(customer_ids),
        "customer_client_map": mappings,
    }


@router.post("/whitelist/reload")
async def reload_whitelist(
    whitelist: CustomerWhitelist = Depends(get_whitelist),
):
    """Reload the whitelist from disk without restarting the server."""
    whitelist.load()
    customer_ids = whitelist.get_all()
    mappings = whitelist.get_all_mappings()
    return {
        "customer_ids": customer_ids,
        "count": len(customer_ids),
        "customer_client_map": mappings,
        "message": "Whitelist reloaded from disk"
    }


# Note: Whitelist editing endpoints removed - edit customer_whitelist.json manually


@router.post("/whitelist/populate-from-ai")
async def populate_whitelist_from_autointegrate(
    ai_service: AutoIntegrateService = Depends(get_ai_service),
    whitelist: CustomerWhitelist = Depends(get_whitelist),
    fleet_id: int = Query(..., description="Fleet ID to fetch ROs from"),
    page_size: int = Query(100, description="Page size for fetching ROs"),
    max_pages: int = Query(100, description="Maximum number of pages to fetch"),
):
    """
    Populate the customer whitelist by fetching all repair orders from AutoIntegrate
    and extracting unique client IDs.

    Returns both the whitelist and a mapping of AI client IDs to client names.
    You need to manually create the customer_client_map in BatchROConfig.
    """
    try:
        # Fetch all ROs from AutoIntegrate
        logger.info(f"Fetching repair orders from AutoIntegrate (fleet_id={fleet_id})...")
        ros = ai_service.list_repair_orders(fleet_id, page_size=page_size, max_pages=max_pages)
        logger.info(f"Found {len(ros)} repair orders")

        # Extract unique AI client IDs and names
        # Search results don't include client details, so we need to fetch full RO details
        ai_clients = {}
        processed_count = 0
        max_to_process = min(len(ros), 100)  # Process up to 100 ROs to avoid rate limits

        logger.info(f"Fetching full details for up to {max_to_process} ROs to extract client information...")

        for idx, ro in enumerate(ros[:max_to_process]):
            if not isinstance(ro, dict):
                continue

            ro_id = ro.get("roId") or ro.get("id")
            if not ro_id:
                continue

            # Fetch full RO to get client details
            try:
                full_ro = ai_service.get_repair_order(ro_id)
                if full_ro and isinstance(full_ro, dict):
                    client = full_ro.get("client")
                    if client and isinstance(client, dict):
                        client_id = client.get("id")
                        client_name = client.get("name", "")
                        if client_id and client_id not in ai_clients:
                            ai_clients[client_id] = client_name
                            logger.info(f"Found client: {client_id} = {client_name}")

                processed_count += 1
                if processed_count % 10 == 0:
                    logger.info(f"Processed {processed_count}/{max_to_process} ROs, found {len(ai_clients)} unique clients so far")

            except Exception as e:
                logger.warning(f"Failed to fetch RO {ro_id}: {e}")
                continue

        logger.info(f"Found {len(ai_clients)} unique AutoIntegrate clients from {processed_count} ROs")

        return {
            "ai_clients": [
                {"id": cid, "name": name}
                for cid, name in sorted(ai_clients.items(), key=lambda x: x[1])
            ],
            "count": len(ai_clients),
            "processed_ros": processed_count,
            "total_ros": len(ros),
            "instructions": (
                "Create a customer_client_map in BatchROConfig to map Excede customer IDs "
                "to AutoIntegrate client IDs. Example: {'100106': 1141346}"
            )
        }

    except Exception as e:
        logger.error(f"Failed to fetch clients from AutoIntegrate: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to fetch clients: {str(e)}")


# ============================================================================
# Customer Queries
# ============================================================================

@router.get(
    "/customers/{customer_id}/invoices",
    response_model=GetCustomerInvoicesResponse,
    summary="Get outstanding invoices for a customer",
)
async def get_customer_invoices(
    customer_id: str,
    cutoff_date: Optional[datetime] = Query(None, description="Statement cutoff date (default: now)"),
    statement_service: StatementService = Depends(get_statement_service),
):
    """
    Get all outstanding invoices for a customer from Excede accounting.

    Returns invoices with balance due (from accounting_general_ledger_schedule_individual_item).
    """
    try:
        total_balance, invoices = statement_service.get_customer_invoices_owed(
            customer_id=customer_id,
            cutoff_date=cutoff_date,
        )

        return GetCustomerInvoicesResponse(
            customer_id=customer_id,
            total_balance=total_balance,
            invoice_count=len(invoices),
            invoices=invoices,
            cutoff_date=cutoff_date or datetime.now(),
        )

    except Exception as e:
        logger.error(f"Failed to get invoices for customer {customer_id}: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to fetch invoices: {str(e)}")


@router.post(
    "/customers/{customer_id}/reconciliation",
    response_model=CustomerReconciliation,
    summary="Get reconciliation status for a customer",
)
async def get_customer_reconciliation(
    customer_id: str,
    config: BatchROConfig,
    orchestrator: BatchROOrchestrator = Depends(get_orchestrator),
):
    """
    Compare Excede invoices vs AutoIntegrate repair orders for a customer.

    Shows which invoices need to be uploaded, which ROs need to be cancelled, etc.
    This is a dry-run query - it doesn't make any changes.
    """
    try:
        return orchestrator.reconcile_customer(customer_id, config)

    except Exception as e:
        logger.error(f"Failed to reconcile customer {customer_id}: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to reconcile: {str(e)}")


# ============================================================================
# Actions (Background Jobs)
# ============================================================================

@router.post(
    "/customers/{customer_id}/find-cancellations",
    response_model=list[InvoiceReconciliation],
    summary="Find ROs that need cancellation",
)
async def find_cancellations(
    customer_id: str,
    config: BatchROConfig,
    orchestrator: BatchROOrchestrator = Depends(get_orchestrator),
):
    """
    Find ROs in AutoIntegrate that should be cancelled (paid by CC, not in Excede).

    This searches AutoIntegrate for ROs with statuses 2 (Awaiting Fleet Approval)
    and 13 (Requires Attention), filters by client name, and compares against
    the current Excede statement.

    This is a slower operation (makes multiple API calls), so run it on a schedule
    rather than in real-time.

    Returns:
        List of ROs that need cancellation
    """
    try:
        return orchestrator.find_cancellation_candidates(customer_id, config)

    except Exception as e:
        logger.error(f"Failed to find cancellations for customer {customer_id}: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@router.post(
    "/sync",
    response_model=StartJobResponse,
    summary="Sync customers (upload/cancel)",
)
async def sync_customers(
    request: SyncCustomersRequest,
    orchestrator: BatchROOrchestrator = Depends(get_orchestrator),
    jobs: JobManager = Depends(get_job_manager),
):
    """
    Synchronize invoices for one or more customers.

    For each customer:
    - Uploads missing invoices to AutoIntegrate
    - Cancels ROs not on Excede statement (likely paid by CC)

    Returns a job ID for tracking progress.
    """
    try:
        # Create job
        job_id = jobs.create_job(
            job_type=JobType.SYNC,
            request_data=request.dict(),
        )

        # Initialize progress
        jobs.update_progress(
            job_id,
            total=len(request.customer_ids),
            processed=0,
            succeeded=0,
            failed=0,
            skipped=0,
        )

        # Execute in background
        def task(jid: str):
            return orchestrator.sync_customers(
                customer_ids=request.customer_ids,
                config=request.config,
                job_id=jid,
                dry_run=request.dry_run,
            )

        jobs.execute_job(job_id, task)

        return StartJobResponse(
            job_id=job_id,
            status=JobStatus.RUNNING,
            message=f"Sync job started for {len(request.customer_ids)} customer(s)",
        )

    except Exception as e:
        logger.error(f"Failed to start sync job: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to start sync: {str(e)}")


@router.post(
    "/upload-invoices",
    response_model=StartJobResponse,
    summary="Manually upload specific invoices",
)
async def upload_invoices(
    request: UploadInvoicesRequest,
    orchestrator: BatchROOrchestrator = Depends(get_orchestrator),
    jobs: JobManager = Depends(get_job_manager),
):
    """
    Manually upload specific invoices to AutoIntegrate.

    This forces upload regardless of existing status.
    """
    try:
        job_id = jobs.create_job(
            job_type=JobType.UPLOAD,
            request_data=request.dict(),
        )

        jobs.update_progress(
            job_id,
            total=len(request.invoice_ids),
            processed=0,
            succeeded=0,
            failed=0,
        )

        def task(jid: str):
            results = []
            for idx, invoice_id in enumerate(request.invoice_ids, 1):
                jobs.update_progress(jid, processed=idx)
                try:
                    # Build minimal reconciliation for upload
                    # Customer ID will be extracted from Excede data automatically
                    from app.schemas.batch_ro import InvoiceReconciliation, ROAction, InvoiceStatus
                    recon = InvoiceReconciliation(
                        invoice_id=invoice_id,
                        excede_info=None,
                        ai_info=None,
                        status=InvoiceStatus.NEEDS_UPLOAD,
                        action=ROAction.UPLOAD,
                        reason="Manual upload requested",
                    )
                    ro_id = orchestrator._upload_invoice(recon, request.config, jid)
                    results.append({"invoice_id": invoice_id, "ro_id": ro_id, "success": True})
                    jobs.update_progress(jid, succeeded=idx)
                except Exception as e:
                    jobs.log(jid, "ERROR", f"Failed to upload {invoice_id}: {e}")
                    results.append({"invoice_id": invoice_id, "error": str(e), "success": False})
                    jobs.update_progress(jid, failed=jobs.get_job(jid).progress.failed + 1)
            return results

        jobs.execute_job(job_id, task)

        return StartJobResponse(
            job_id=job_id,
            status=JobStatus.RUNNING,
            message=f"Upload job started for {len(request.invoice_ids)} invoice(s)",
        )

    except Exception as e:
        logger.error(f"Failed to start upload job: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to start upload: {str(e)}")


@router.post(
    "/cancel-ros",
    response_model=StartJobResponse,
    summary="Cancel repair orders",
)
async def cancel_ros(
    request: CancelROsRequest,
    ai_service: AutoIntegrateService = Depends(get_ai_service),
    jobs: JobManager = Depends(get_job_manager),
):
    """
    Cancel specific repair orders in AutoIntegrate.
    """
    try:
        job_id = jobs.create_job(
            job_type=JobType.CANCEL,
            request_data=request.dict(),
        )

        jobs.update_progress(
            job_id,
            total=len(request.ro_ids),
            processed=0,
            succeeded=0,
            failed=0,
        )

        def task(jid: str):
            results = []
            for idx, ro_id in enumerate(request.ro_ids, 1):
                jobs.update_progress(jid, processed=idx)
                try:
                    result = ai_service.cancel_repair_order(ro_id, request.reason, request.reason_id)
                    results.append(result)
                    if result.get("success"):
                        jobs.update_progress(jid, succeeded=idx)
                    else:
                        jobs.update_progress(jid, failed=jobs.get_job(jid).progress.failed + 1)
                except Exception as e:
                    jobs.log(jid, "ERROR", f"Failed to cancel RO {ro_id}: {e}")
                    results.append({"ro_id": ro_id, "error": str(e), "success": False})
                    jobs.update_progress(jid, failed=jobs.get_job(jid).progress.failed + 1)
            return results

        jobs.execute_job(job_id, task)

        return StartJobResponse(
            job_id=job_id,
            status=JobStatus.RUNNING,
            message=f"Cancel job started for {len(request.ro_ids)} RO(s)",
        )

    except Exception as e:
        logger.error(f"Failed to start cancel job: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to start cancel: {str(e)}")


# ============================================================================
# Job Management
# ============================================================================

@router.get(
    "/jobs/{job_id}",
    response_model=JobInfo,
    summary="Get job status",
)
async def get_job_status(
    job_id: str,
    jobs: JobManager = Depends(get_job_manager),
):
    """Get current status and progress of a background job."""
    job = jobs.get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job


@router.get(
    "/jobs/{job_id}/logs",
    response_model=list[JobLogEntry],
    summary="Get job logs",
)
async def get_job_logs(
    job_id: str,
    limit: int = Query(100, ge=1, le=1000, description="Max number of log entries"),
    jobs: JobManager = Depends(get_job_manager),
):
    """Get logs for a background job (most recent first)."""
    job = jobs.get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    return jobs.get_job_logs(job_id, limit=limit)


@router.get(
    "/jobs/{job_id}/results",
    response_model=JobResult,
    summary="Get job results",
)
async def get_job_results(
    job_id: str,
    jobs: JobManager = Depends(get_job_manager),
):
    """Get final results from a completed job."""
    job = jobs.get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    result = jobs.get_job_results(job_id)
    if not result:
        raise HTTPException(status_code=404, detail="Job results not available")

    return result


# ============================================================================
# Duplicate Invoice Management
# ============================================================================

@router.get(
    "/duplicates/find",
    summary="Find duplicate invoices (active with paid counterpart)",
)
async def find_duplicate_invoices(
    ai_service: AutoIntegrateService = Depends(get_ai_service),
):
    """
    Find active invoices that have a paid counterpart.

    Returns a list of invoice numbers where:
    - At least one RO has status 15 (Paid)
    - At least one other RO has a non-cancelled status (active duplicate)
    """
    try:
        logger.info("Searching for duplicate invoices...")

        # Search both active and archive for all ROs with pagination
        duplicates = []
        all_ros = []

        # Function to fetch all pages
        def fetch_all_pages(endpoint_path: str, endpoint_name: str):
            results = []
            page_num = 0
            page_size = 10  # API seems to have max page size limit, use same as web interface
            seen_ro_ids = set()
            max_pages = 1000  # Safety limit

            while page_num < max_pages:
                # Check if endpoint already has query params
                separator = "&" if "?" in endpoint_path else "?"
                path = f"{endpoint_path}{separator}pageSize={page_size}&pageNumber={page_num}"
                logger.info(f"  Fetching {endpoint_name} page {page_num}...")

                resp = ai_service.client.request("GET", path)
                if resp.status_code != 200:
                    logger.warning(f"  {endpoint_name} page {page_num} returned status {resp.status_code}")
                    break

                data = resp.json()
                items = []
                more_data = False

                if isinstance(data, dict):
                    result = data.get("result", {})
                    items = result.get("items", [])
                    more_data = result.get("moreData", False)
                elif isinstance(data, list):
                    items = data

                # No items on this page - we've reached the end
                if not items or len(items) == 0:
                    logger.info(f"    Page {page_num} returned 0 items - end of results")
                    break

                # Check if we're seeing duplicate ROs (API returning same results)
                new_items = 0
                for item in items:
                    ro_id = item.get("roId") or item.get("id")
                    if ro_id and ro_id not in seen_ro_ids:
                        seen_ro_ids.add(ro_id)
                        results.append(item)
                        new_items += 1

                logger.info(f"    Got {len(items)} RO(s) ({new_items} new, {len(items) - new_items} duplicates), moreData={more_data}")

                # If we got no new items, API is returning duplicates - stop
                if new_items == 0:
                    logger.warning(f"    Page {page_num} had no new ROs (all duplicates) - stopping")
                    break

                # If moreData is False, we've reached the end
                if not more_data:
                    logger.info(f"    moreData=False - end of results")
                    break

                page_num += 1

            if page_num >= max_pages:
                logger.warning(f"  Reached max page limit ({max_pages}), stopping")

            logger.info(f"  Total from {endpoint_name}: {len(results)} unique RO(s)")
            return results

        # Get all active ROs
        active_results = fetch_all_pages("/RepairOrders/Search/Shop", "Active")
        all_ros.extend(active_results)

        # Get only PAID archived ROs (roStatusGroup=12 filters for paid invoices)
        # This is much more efficient than fetching all archived ROs
        archive_results = fetch_all_pages("/RepairOrders/Search/Shop/Archive?roStatusGroup=12", "Archive (Paid)")
        all_ros.extend(archive_results)

        logger.info(f"Total ROs fetched: {len(all_ros)}")

        # Group by invoice number
        invoice_groups = {}
        for ro in all_ros:
            invoice_num = ro.get("invoiceNumber") or ro.get("invoice")
            if not invoice_num:
                continue

            if invoice_num not in invoice_groups:
                invoice_groups[invoice_num] = []

            invoice_groups[invoice_num].append({
                "ro_id": ro.get("roId") or ro.get("id"),
                "status": ro.get("status") or ro.get("statusId"),
                "status_name": ro.get("statusName"),
                "invoice_number": invoice_num,
            })

        logger.info(f"Grouped into {len(invoice_groups)} unique invoice(s)")

        # Find duplicates: invoices with both paid and active ROs
        for invoice_num, ros in invoice_groups.items():
            if len(ros) <= 1:
                continue  # Not a duplicate

            has_paid = any(ro["status"] == 15 for ro in ros)
            has_active = any(ro["status"] not in [15, 17] for ro in ros)  # Not paid, not cancelled

            if has_paid and has_active:
                duplicates.append({
                    "invoice_number": invoice_num,
                    "total_ros": len(ros),
                    "ros": ros,
                })

        logger.info(f"Found {len(duplicates)} invoice(s) with duplicates")

        return {
            "total_duplicates": len(duplicates),
            "duplicates": duplicates,
        }

    except Exception as e:
        logger.error(f"Failed to find duplicates: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@router.post(
    "/duplicates/cancel-active",
    summary="Cancel active ROs that have paid counterparts",
)
async def cancel_duplicate_active_ros(
    request: CancelDuplicatesRequest,
    ai_service: AutoIntegrateService = Depends(get_ai_service),
    jobs: JobManager = Depends(get_job_manager),
):
    """
    Cancel active ROs for invoices that have paid counterparts.

    This will:
    1. Find all ROs for the given invoice numbers
    2. Identify which ones are active (not paid, not cancelled)
    3. Cancel those active ROs
    4. Leave the paid ROs untouched
    """
    try:
        job_id = jobs.create_job(
            job_type=JobType.CANCEL,
            request_data={"invoice_numbers": request.invoice_numbers, "reason": request.reason},
        )

        def task(jid: str):
            results = []
            total_cancelled = 0

            for invoice_num in request.invoice_numbers:
                jobs.log(jid, "INFO", f"Processing duplicates for invoice: {invoice_num}")

                try:
                    # Search for all ROs with this invoice number
                    existing_ros = ai_service.search_ros_by_invoice(invoice_num)

                    if not existing_ros:
                        jobs.log(jid, "WARNING", f"No ROs found for invoice {invoice_num}")
                        results.append({
                            "invoice_number": invoice_num,
                            "success": False,
                            "error": "No ROs found",
                            "cancelled_count": 0,
                        })
                        continue

                    # Filter to only matching invoice numbers
                    matching_ros = [
                        ro for ro in existing_ros
                        if (ro.get("invoiceNumber") or ro.get("invoice") or "").lower() == invoice_num.lower()
                    ]

                    if not matching_ros:
                        jobs.log(jid, "WARNING", f"No matching ROs for invoice {invoice_num}")
                        results.append({
                            "invoice_number": invoice_num,
                            "success": False,
                            "error": "No matching ROs",
                            "cancelled_count": 0,
                        })
                        continue

                    # Check if there's a paid version
                    has_paid = any(ro.get("status") == 15 or ro.get("statusId") == 15 for ro in matching_ros)

                    if not has_paid:
                        jobs.log(jid, "WARNING", f"Invoice {invoice_num} has no paid RO - skipping")
                        results.append({
                            "invoice_number": invoice_num,
                            "success": False,
                            "error": "No paid RO found",
                            "cancelled_count": 0,
                        })
                        continue

                    # Find active ROs (not paid, not already cancelled)
                    active_ros = [
                        ro for ro in matching_ros
                        if ro.get("status") not in [15, 17] and ro.get("statusId") not in [15, 17]
                    ]

                    if not active_ros:
                        jobs.log(jid, "INFO", f"Invoice {invoice_num} has no active duplicates")
                        results.append({
                            "invoice_number": invoice_num,
                            "success": True,
                            "message": "No active duplicates",
                            "cancelled_count": 0,
                        })
                        continue

                    # Cancel the active ROs
                    cancelled_ros = []
                    for ro in active_ros:
                        ro_id = ro.get("roId") or ro.get("id")
                        status_name = ro.get("statusName")

                        jobs.log(jid, "INFO", f"  Cancelling RO {ro_id} (status: {status_name})")

                        try:
                            cancel_result = ai_service.cancel_repair_order(ro_id, request.reason, request.reason_id)
                            cancelled_ros.append({
                                "ro_id": ro_id,
                                "previous_status": status_name,
                                "result": cancel_result,
                            })
                            total_cancelled += 1
                        except Exception as e:
                            jobs.log(jid, "ERROR", f"  Failed to cancel RO {ro_id}: {e}")
                            cancelled_ros.append({
                                "ro_id": ro_id,
                                "error": str(e),
                            })

                    cancelled_count = len([r for r in cancelled_ros if "error" not in r])
                    results.append({
                        "invoice_number": invoice_num,
                        "success": cancelled_count > 0,
                        "cancelled_count": cancelled_count,
                        "cancelled_ros": cancelled_ros,
                    })

                except Exception as e:
                    jobs.log(jid, "ERROR", f"Failed to process invoice {invoice_num}: {e}")
                    results.append({
                        "invoice_number": invoice_num,
                        "success": False,
                        "error": str(e),
                        "cancelled_count": 0,
                    })

            jobs.log(jid, "INFO", f"Completed: Cancelled {total_cancelled} duplicate RO(s)")
            return results

        jobs.execute_job(job_id, task)

        return StartJobResponse(
            job_id=job_id,
            status=JobStatus.RUNNING,
            message=f"Started duplicate cleanup job for {len(request.invoice_numbers)} invoice(s)",
        )

    except Exception as e:
        logger.error(f"Failed to start duplicate cleanup: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))
