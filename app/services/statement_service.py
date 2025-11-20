# app/services/statement_service.py
"""
Service for fetching customer accounting statements from Excede.
Uses the accounting_general_ledger_schedule endpoints to get outstanding invoices.
"""
from __future__ import annotations

import logging
from datetime import datetime
from typing import Optional

from app.infrastructure.excede_client import ExcedeGateway
from app.schemas.batch_ro import ExcedeInvoiceInfo

logger = logging.getLogger(__name__)


class StatementService:
    """Service for fetching customer statements and invoice data from Excede."""

    def __init__(self, excede_gateway: ExcedeGateway):
        self.excede = excede_gateway

    def get_customer_invoices_owed(
        self,
        customer_id: str,
        cutoff_date: Optional[datetime] = None,
    ) -> tuple[float, list[ExcedeInvoiceInfo]]:
        """
        Get all outstanding invoices for a customer from Excede accounting.

        Uses the individual_item endpoint which returns open AR items (invoices with balance due).

        Args:
            customer_id: Excede customer ID (CusId)
            cutoff_date: Statement cutoff date (default: now)

        Returns:
            Tuple of (total_balance, list_of_invoices)
        """
        if cutoff_date is None:
            cutoff_date = datetime.now()

        logger.info(f"Fetching invoices owed for customer {customer_id}")

        try:
            # Import the request model
            from excede_sdk.excede_api_client.models.account_general_ledger_schedule_open_request import (
                AccountGeneralLedgerScheduleOpenRequest,
            )

            # Build request using SDK model
            request = AccountGeneralLedgerScheduleOpenRequest(
                mca_id="1011200110",  # AR control account
                ctrl=customer_id,
                date_cut_off=cutoff_date,
                posted=1,
            )

            # Call via SDK dispatch
            result = self.excede._client.dispatch(
                "excede_sdk.excede_api_client.api.accounting_general_ledger_schedule.post_api_accounting_general_ledger_schedule_individual_item",
                body=request,
            )

            # Handle empty results
            if result is None or (isinstance(result, list) and len(result) == 0):
                logger.info(f"Customer {customer_id} has no outstanding invoices")
                return 0.0, []

            # Parse items (result is list[RPTACITM])
            from excede_sdk.excede_api_client.types import UNSET, Unset

            invoices: list[ExcedeInvoiceInfo] = []
            total_balance = 0.0

            for item in result:
                # RPTACITM model has amt_due attribute (handle UNSET)
                amt_due_val = item.amt_due if not isinstance(item.amt_due, Unset) else 0
                amt_due = float(amt_due_val or 0)
                total_balance += amt_due

                # Extract invoice ID from xref field (typically the invoice number)
                xref_val = item.xref if not isinstance(item.xref, Unset) else ""
                xref = str(xref_val or "")
                if not xref:
                    continue

                # Handle optional date fields (convert datetime to string)
                date_create_val = item.date_create if not isinstance(item.date_create, Unset) else None
                date_create_str = date_create_val.isoformat() if date_create_val else None

                date_due_val = item.date_due if not isinstance(item.date_due, Unset) else None
                date_due_str = date_due_val.isoformat() if date_due_val else None

                des = item.des if not isinstance(item.des, Unset) else None

                invoices.append(ExcedeInvoiceInfo(
                    invoice_id=xref,
                    customer_id=customer_id,
                    amount_due=amt_due,
                    date_created=date_create_str,
                    date_due=date_due_str,
                    description=des,  # Use the description from Excede
                ))

            logger.info(f"Customer {customer_id}: {len(invoices)} invoices, ${total_balance:,.2f} owed")
            return total_balance, invoices

        except Exception as e:
            logger.error(f"Failed to fetch invoices for customer {customer_id}: {e}", exc_info=True)
            raise

    def get_invoice_headers_by_id(self, invoice_id: str) -> list:
        """
        Get service order headers for a specific invoice ID.

        Args:
            invoice_id: Excede invoice ID (e.g., "RA100:01" which is InvoiceSlsId)

        Returns:
            List of SVSLS (service order header) records
        """
        where = f'InvoiceSlsId == "{invoice_id}"'
        headers = self.excede.search_service_order_headers(where=where, limit=200)
        logger.debug(f"Found {len(headers)} header(s) for invoice {invoice_id}")
        return headers

    def get_operations_for_invoice(self, invoice_id: str) -> list:
        """
        Get all operations (jobs) for an invoice.

        Args:
            invoice_id: Excede invoice ID

        Returns:
            List of SVSLSOPS (operation) records
        """
        # First get headers to get SlsId values
        headers = self.get_invoice_headers_by_id(invoice_id)
        if not headers:
            return []

        # Get operations for all SlsIds
        sls_ids = [h.id for h in headers if h.id]
        if not sls_ids:
            return []

        logger.info(f"Looking for operations with SlsIds: {sls_ids}")
        sls_id_list = ",".join(f'"{sid}"' for sid in sls_ids)
        where = f"SlsId in ({sls_id_list})"
        operations = self.excede.search_service_order_operations(where=where, limit=500)
        logger.info(f"Found {len(operations)} operation(s) for invoice {invoice_id}")
        if operations:
            logger.info(f"First operation: SlsId={getattr(operations[0], 'sls_id', None)}, OpsId={getattr(operations[0], 'ops_id', None)}")
        return operations

    def get_items_for_operations(self, operation_ids: list[int]) -> list:
        """
        Get all line items for given operation IDs.

        Args:
            operation_ids: List of OpsId values

        Returns:
            List of SVSLSITM (item) records
        """
        if not operation_ids:
            return []

        logger.info(f"Looking for items with OpsIds: {operation_ids}")
        ops_id_list = ",".join(str(oid) for oid in operation_ids)
        where = f"OpsId in ({ops_id_list})"
        items = self.excede.search_service_order_items(where=where, limit=1000)
        logger.warning(f"Found {len(items)} item(s) for {len(operation_ids)} operations (limit=1000, may be truncated!)")
        if items:
            sample_ops_ids = list(set([getattr(item, 'ops_id', None) for item in items[:10]]))
            logger.info(f"Sample OpsIds from first 10 items: {sample_ops_ids}")
        return items

    def get_items_for_operations_and_service_orders(self, sls_ids: list[str], operation_ids: list[int]) -> list:
        """
        Get all line items for given service order IDs AND operation IDs.
        This ensures we only get items for the specific service orders we care about.

        Args:
            sls_ids: List of SlsId values
            operation_ids: List of OpsId values

        Returns:
            List of SVSLSITM (item) records
        """
        if not sls_ids or not operation_ids:
            return []

        logger.info(f"Looking for items with SlsIds={sls_ids} AND OpsIds={operation_ids}")

        # Build WHERE clause with BOTH SlsId and OpsId filters
        sls_id_list = ",".join(f'"{sid}"' for sid in sls_ids)
        ops_id_list = ",".join(str(oid) for oid in operation_ids)
        where = f"SlsId in ({sls_id_list}) AND OpsId in ({ops_id_list})"

        items = self.excede.search_service_order_items(where=where, limit=1000)
        logger.info(f"Found {len(items)} item(s) for {len(sls_ids)} service order(s) and {len(operation_ids)} operation(s)")

        if len(items) >= 1000:
            logger.warning("Hit 1000 item limit - results may be truncated!")

        if items:
            sample_ops_ids = list(set([getattr(item, 'ops_id', None) for item in items[:10]]))
            sample_sls_ids = list(set([getattr(item, 'sls_id', None) for item in items[:10]]))
            logger.info(f"Sample from first 10 items - OpsIds: {sample_ops_ids}, SlsIds: {sample_sls_ids}")

        return items

    def get_full_invoice_data(self, invoice_id: str) -> dict:
        """
        Get complete invoice data including headers, operations, and items.

        Args:
            invoice_id: Excede invoice ID

        Returns:
            Dict with keys: headers, operations, items, itemsByOperation
        """
        logger.info(f"Fetching full data for invoice {invoice_id}")

        headers = self.get_invoice_headers_by_id(invoice_id)
        operations = self.get_operations_for_invoice(invoice_id)

        # Get all items for all operations
        # IMPORTANT: Filter by BOTH SlsId and OpsId to avoid getting items from other service orders
        sls_ids = [h.id for h in headers if h.id]
        operation_ids = [op.ops_id for op in operations if op.ops_id]
        items = self.get_items_for_operations_and_service_orders(sls_ids, operation_ids)

        # Group items by operation
        items_by_operation = {}
        for item in items:
            ops_id = item.ops_id
            if ops_id:
                items_by_operation.setdefault(ops_id, []).append(item)

        return {
            "headers": headers,
            "operations": operations,
            "items": items,
            "itemsByOperation": items_by_operation,
        }
