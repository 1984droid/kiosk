"""
Excede data sync service
Maps Excede SDK models to Django models and performs upserts
"""

import logging
from datetime import datetime
from decimal import Decimal
from typing import Any, Optional

from django.db import transaction
from django.utils import timezone

from core.models import (
    Branch,
    Employee,
    EmployeePunch,
    Customer,
    ServiceOrder,
    ServiceOrderOperation,
    ServiceOrderItem,
    PartsOrder,
    PartsOrderItem,
    PartsTransfer,
    PartsTransferItem,
)
from core.services.excede_client import ExcedeAPIClient

logger = logging.getLogger(__name__)


class ExcedeSyncService:
    """
    Service to sync data from Excede API to Django models
    Handles field mapping and upsert logic
    """

    def __init__(self, client: ExcedeAPIClient):
        self.client = client

    @staticmethod
    def _safe_decimal(value: Any, default: Decimal = Decimal("0.00")) -> Decimal:
        """Safely convert to Decimal"""
        if value is None:
            return default
        try:
            return Decimal(str(value))
        except:
            return default

    @staticmethod
    def _safe_datetime(value: Any) -> Optional[datetime]:
        """Safely convert to datetime"""
        if value is None:
            return None
        if isinstance(value, datetime):
            # Make timezone-aware if naive
            if timezone.is_naive(value):
                return timezone.make_aware(value)
            return value
        return None

    @staticmethod
    def _safe_str(value: Any) -> Optional[str]:
        """Safely convert to string"""
        if value is None:
            return None
        return str(value)

    @staticmethod
    def _safe_bool(value: Any) -> bool:
        """Safely convert to boolean"""
        if value is None:
            return False
        if isinstance(value, bool):
            return value
        if isinstance(value, int):
            return value != 0
        return False

    # ========================================================================
    # MASTER DATA SYNC
    # ========================================================================

    def sync_branches(self, where: str = "") -> int:
        """Sync branches from Excede"""
        logger.info(f"Syncing branches with where='{where}'")
        branches_data = self.client.search_branches(where=where, limit=1000)

        count = 0
        for brn in branches_data:
            try:
                Branch.objects.update_or_create(
                    brn_id=self._safe_str(brn.id),
                    defaults={
                        "brn_name": self._safe_str(brn.name) or "",
                        "brn_desc": self._safe_str(getattr(brn, "description", None)),
                        "active": not self._safe_bool(getattr(brn, "inactive", 0)),
                    },
                )
                count += 1
            except Exception as e:
                logger.error(f"Error syncing branch {brn.id}: {e}")

        logger.info(f"Synced {count} branches")
        return count

    def sync_employees(self, where: str = "") -> int:
        """Sync employees from Excede"""
        logger.info(f"Syncing employees with where='{where}'")
        employees_data = self.client.search_employees(where=where, limit=5000)

        count = 0
        for emp in employees_data:
            try:
                brn_id = self._safe_str(emp.brn_id)
                if not brn_id:
                    continue

                # Ensure branch exists
                if not Branch.objects.filter(brn_id=brn_id).exists():
                    logger.warning(f"Branch {brn_id} not found for employee {emp.id}")
                    continue

                Employee.objects.update_or_create(
                    emp_id=self._safe_str(emp.id),
                    defaults={
                        "brn_id_id": brn_id,
                        "emp_fname": self._safe_str(emp.name_first) or "",
                        "emp_lname": self._safe_str(emp.name_last) or "",
                        "emp_title": self._safe_str(getattr(emp, "title", None)),
                        "active": not self._safe_bool(getattr(emp, "inactive", 0)),
                    },
                )
                count += 1
            except Exception as e:
                logger.error(f"Error syncing employee {emp.id}: {e}")

        logger.info(f"Synced {count} employees")
        return count

    def sync_employee_punches(self, where: str = "", limit: int = 50000) -> int:
        """
        Sync employee time punches from Excede

        Common filters:
        - DateStart ge DateTime(2025,1,1) - Punches after Jan 1, 2025
        - EmpId eq "114" - Punches for specific employee
        - DateEnd eq null - Currently clocked in punches
        """
        logger.info(f"Syncing employee punches with where='{where}'")
        punches_data = self.client.search_employee_punches(where=where, limit=limit)

        count = 0
        for punch in punches_data:
            try:
                emp_id = self._safe_str(punch.emp_id)
                if not emp_id:
                    continue

                # Ensure employee exists
                if not Employee.objects.filter(emp_id=emp_id).exists():
                    logger.warning(f"Employee {emp_id} not found for punch {punch.id}")
                    continue

                # Parse dates
                date_start = self._safe_datetime(punch.date_start)
                date_end = self._safe_datetime(getattr(punch, "date_end", None))
                date_updated = self._safe_datetime(getattr(punch, "date_update", None))

                EmployeePunch.objects.update_or_create(
                    id=int(punch.id),
                    defaults={
                        "emp_id_id": emp_id,
                        "parent_punch_id": int(punch.parent_itm_id) if punch.parent_itm_id else None,
                        "punch_type": int(punch.itm_typ) if punch.itm_typ else 0,
                        "description": self._safe_str(getattr(punch, "des", None)),
                        "reason": self._safe_str(getattr(punch, "reason", None)),
                        "date_start": date_start,
                        "date_end": date_end,
                        "mins_elapsed": int(punch.mins_elapsed) if punch.mins_elapsed else 0,
                        "hours_type": int(punch.hrs_typ) if punch.hrs_typ else 0,
                        "cost_per_hour": self._safe_decimal(getattr(punch, "amt_cost_hrs", 0)),
                        "updated_by_emp_id": self._safe_str(getattr(punch, "update_emp_id", None)),
                        "date_updated": date_updated,
                    },
                )
                count += 1
            except Exception as e:
                logger.error(f"Error syncing punch {punch.id}: {e}")

        logger.info(f"Synced {count} employee punches")
        return count

    def sync_customers(self, where: str = "") -> int:
        """Sync customers from Excede"""
        logger.info(f"Syncing customers with where='{where}'")
        customers_data = self.client.search_customers(where=where, limit=10000)

        count = 0
        for cus in customers_data:
            try:
                Customer.objects.update_or_create(
                    cus_id=self._safe_str(cus.id),
                    defaults={
                        "cus_name": self._safe_str(cus.name) or "",
                        "cus_type": self._safe_str(getattr(cus, "type", None)),
                        "cus_phone": self._safe_str(getattr(cus, "phone1", None)),
                        "cus_email": self._safe_str(getattr(cus, "email", None)),
                        "active": not self._safe_bool(getattr(cus, "inactive", 0)),
                    },
                )
                count += 1
            except Exception as e:
                logger.error(f"Error syncing customer {cus.id}: {e}")

        logger.info(f"Synced {count} customers")
        return count

    # ========================================================================
    # SERVICE OPERATIONS SYNC
    # ========================================================================

    @transaction.atomic
    def sync_service_orders(self, where: str = "", include_children: bool = True) -> int:
        """Sync service orders from Excede"""
        logger.info(f"Syncing service orders with where='{where}'")
        orders_data = self.client.search_service_orders(where=where, limit=10000)

        if not orders_data:
            logger.info("No orders to sync")
            return 0

        # Collect all order IDs for bulk child fetching
        order_ids = []

        count = 0
        for sls in orders_data:
            try:
                sls_id = self._safe_str(sls.id)
                brn_id = self._safe_str(sls.brn_id)

                if not sls_id or not brn_id:
                    continue

                # Ensure branch exists
                if not Branch.objects.filter(brn_id=brn_id).exists():
                    logger.warning(f"Branch {brn_id} not found for service order {sls_id}")
                    continue

                # Get foreign key IDs (can be null)
                cus_id = self._safe_str(sls.cus_id)
                emp_id = self._safe_str(sls.emp_id)

                service_order, created = ServiceOrder.objects.update_or_create(
                    id=sls_id,
                    defaults={
                        "brn_id_id": brn_id,
                        "cus_id_id": cus_id if cus_id and Customer.objects.filter(cus_id=cus_id).exists() else None,
                        "emp_id_id": emp_id if emp_id and Employee.objects.filter(emp_id=emp_id).exists() else None,
                        "sls_typ_id": self._safe_str(sls.sls_typ_id),
                        "status_code": self._safe_str(getattr(sls, "status", None)),
                        "estimate": self._safe_bool(getattr(sls, "estimate", 0)),
                        "date_created": self._safe_datetime(getattr(sls, "date_create", None)),
                        "date_promised": self._safe_datetime(getattr(sls, "date_promise", None)),
                        "date_invoice": self._safe_datetime(sls.date_invoice) or timezone.now(),
                        "date_closed": self._safe_datetime(getattr(sls, "date_closed", None)),
                        # Revenue
                        "amt_labor": self._safe_decimal(sls.amt_labor),
                        "amt_parts": self._safe_decimal(sls.amt_parts),
                        "amt_sublet": self._safe_decimal(sls.amt_sublet),
                        "amt_misc": self._safe_decimal(sls.amt_misc),
                        "amt_supplies": self._safe_decimal(sls.amt_supplies),
                        "amt_diagnostic": self._safe_decimal(sls.amt_diagnostic),
                        "amt_subtotal": self._safe_decimal(sls.amt_subtotal),
                        "amt_tax": self._safe_decimal(getattr(sls, "amt_tax1", 0)) + self._safe_decimal(getattr(sls, "amt_tax2", 0)),
                        "amt_total": self._safe_decimal(getattr(sls, "amt_total", 0)),
                        # Costs
                        "amt_cost_parts": self._safe_decimal(sls.amt_cost_parts),
                        "amt_cost_sublet": self._safe_decimal(sls.amt_cost_sublet),
                        "amt_cost_misc": self._safe_decimal(sls.amt_cost_misc),
                        "amt_cost_total": self._safe_decimal(sls.amt_cost_subtotal),
                    },
                )
                count += 1
                order_ids.append(sls_id)

            except Exception as e:
                logger.error(f"Error syncing service order {sls.id}: {e}")

        logger.info(f"Synced {count} service orders")

        # Sync child records in bulk if requested
        if include_children and order_ids:
            logger.info(f"Syncing children for {len(order_ids)} orders...")
            self._sync_service_order_children_bulk(order_ids)

        return count

    def _sync_service_order_children_bulk(self, order_ids: list):
        """
        Sync operations and items for multiple service orders in bulk
        Much more efficient than per-order API calls
        """
        if not order_ids:
            return

        # Build WHERE clause with OR conditions for all order IDs
        # Use batches of 100 to avoid URL length limits
        batch_size = 100

        for i in range(0, len(order_ids), batch_size):
            batch = order_ids[i:i + batch_size]

            # Build OR clause: (SlsId eq "id1" or SlsId eq "id2" or ...)
            or_clauses = [f'SlsId eq "{oid}"' for oid in batch]
            where_batch = " or ".join(or_clauses)

            logger.info(f"Syncing operations for batch {i//batch_size + 1} ({len(batch)} orders)...")

            # Fetch ALL operations for this batch in ONE API call
            ops_data = self.client.search_service_order_operations(where=where_batch, limit=50000)

            for op in ops_data:
                try:
                    sls_id = self._safe_str(op.sls_id)
                    emp_id = self._safe_str(op.emp_id)

                    ServiceOrderOperation.objects.update_or_create(
                        service_order_id=sls_id,
                        line_num=int(op.ops_id) if op.ops_id else 0,
                        defaults={
                            "op_code": self._safe_str(getattr(op, "job_id", None)),
                            "op_description": self._safe_str(getattr(op, "condition", None)) or self._safe_str(getattr(op, "correction", None)),
                            "emp_id_id": emp_id if emp_id and Employee.objects.filter(emp_id=emp_id).exists() else None,
                            "hours_sold": self._safe_decimal(0),  # Not in SVSLSOPS
                            "hours_actual": self._safe_decimal(0),  # Not in SVSLSOPS
                            "hours_flat_rate": self._safe_decimal(0),  # Not in SVSLSOPS
                            "labor_rate": self._safe_decimal(0),  # Not in SVSLSOPS
                            "labor_amount": self._safe_decimal(getattr(op, "amt_labor", 0)),
                            "warranty": self._safe_bool(0),  # Not in SVSLSOPS
                            "internal": self._safe_bool(0),  # Not in SVSLSOPS
                        },
                    )
                except Exception as e:
                    logger.error(f"Error syncing operation: {e}")

            logger.info(f"Synced {len(ops_data)} operations")

            logger.info(f"Syncing items for batch {i//batch_size + 1}...")

            # Fetch ALL items for this batch in ONE API call
            items_data = self.client.search_service_order_items(where=where_batch, limit=50000)

            for item in items_data:
                try:
                    sls_id = self._safe_str(item.sls_id)

                    ServiceOrderItem.objects.update_or_create(
                        service_order_id=sls_id,
                        line_num=int(item.id) if item.id else 0,
                        defaults={
                            "part_number": self._safe_str(getattr(item, "sv_itm", None)) or "",
                            "description": self._safe_str(getattr(item, "des", None)),
                            "qty_ordered": self._safe_decimal(getattr(item, "qty_ship", 0)),  # Use qty_ship as ordered
                            "qty_shipped": self._safe_decimal(getattr(item, "qty_ship", 0)),
                            "unit_price": self._safe_decimal(getattr(item, "amt_price", 0)),
                            "unit_cost": self._safe_decimal(getattr(item, "amt_cost", 0)),
                            "total_price": self._safe_decimal(getattr(item, "amt_price", 0)),  # Calculate if needed
                            "total_cost": self._safe_decimal(getattr(item, "amt_cost", 0)),  # Calculate if needed
                        },
                    )
                except Exception as e:
                    logger.error(f"Error syncing item: {e}")

            logger.info(f"Synced {len(items_data)} items")

    # ========================================================================
    # PARTS SALES SYNC (Branch 180)
    # ========================================================================

    @transaction.atomic
    def sync_parts_orders(self, where: str = "", include_items: bool = True) -> int:
        """Sync parts orders from Excede"""
        logger.info(f"Syncing parts orders with where='{where}'")
        orders_data = self.client.search_parts_orders(where=where, limit=10000)

        count = 0
        for pts in orders_data:
            try:
                pts_id = self._safe_str(pts.id)
                brn_id = self._safe_str(pts.brn_id)

                if not pts_id or not brn_id:
                    continue

                if not Branch.objects.filter(brn_id=brn_id).exists():
                    continue

                cus_id = self._safe_str(pts.cus_id)
                emp_id = self._safe_str(pts.emp_id)

                parts_order, created = PartsOrder.objects.update_or_create(
                    id=pts_id,
                    defaults={
                        "brn_id_id": brn_id,
                        "cus_id_id": cus_id if cus_id and Customer.objects.filter(cus_id=cus_id).exists() else None,
                        "emp_id_id": emp_id if emp_id and Employee.objects.filter(emp_id=emp_id).exists() else None,
                        "date_created": self._safe_datetime(getattr(pts, "date_create", None)),
                        "date_invoice": self._safe_datetime(pts.date_invoice) or timezone.now(),
                        "amt_parts": self._safe_decimal(getattr(pts, "amt_parts", 0)),
                        "amt_cost_parts": self._safe_decimal(getattr(pts, "amt_cost_parts", 0)),
                        "amt_tax": self._safe_decimal(getattr(pts, "amt_tax", 0)),
                        "amt_total": self._safe_decimal(getattr(pts, "amt_total", 0)),
                    },
                )
                count += 1

                if include_items:
                    self._sync_parts_order_items(pts_id)

            except Exception as e:
                logger.error(f"Error syncing parts order {pts.id}: {e}")

        logger.info(f"Synced {count} parts orders")
        return count

    def _sync_parts_order_items(self, pts_id: str):
        """Sync items for a parts order"""
        where_items = f'SlsId eq "{pts_id}"'
        items_data = self.client.search_parts_order_items(where=where_items, limit=1000)

        for item in items_data:
            try:
                PartsOrderItem.objects.update_or_create(
                    parts_order_id=pts_id,
                    line_num=int(item.id) if item.id else 0,
                    defaults={
                        "part_number": self._safe_str(getattr(item, "pt_itm", None)) or "",
                        "description": self._safe_str(getattr(item, "des", None)),
                        "qty_sold": self._safe_decimal(getattr(item, "qty_ship", 0)),
                        "unit_price": self._safe_decimal(getattr(item, "amt_price", 0)),
                        "unit_cost": self._safe_decimal(getattr(item, "amt_cost", 0)),
                        "total_price": self._safe_decimal(getattr(item, "amt_price", 0)),
                        "total_cost": self._safe_decimal(getattr(item, "amt_cost", 0)),
                    },
                )
            except Exception as e:
                logger.error(f"Error syncing parts item for {pts_id}: {e}")

    # ========================================================================
    # PARTS TRANSFERS SYNC (Branch 180 support)
    # ========================================================================

    @transaction.atomic
    def sync_parts_transfers(self, where: str = "", include_items: bool = True) -> int:
        """Sync parts transfers from Excede"""
        logger.info(f"Syncing parts transfers with where='{where}'")
        transfers_data = self.client.search_parts_transfers(where=where, limit=5000)

        count = 0
        for trf in transfers_data:
            try:
                trf_id = self._safe_str(trf.id)
                from_brn = self._safe_str(getattr(trf, "brn_id_sent", None))
                to_brn = self._safe_str(getattr(trf, "brn_id_accept", None))

                if not trf_id or not from_brn or not to_brn:
                    continue

                if not Branch.objects.filter(brn_id=from_brn).exists():
                    continue
                if not Branch.objects.filter(brn_id=to_brn).exists():
                    continue

                emp_id = self._safe_str(trf.emp_id)

                transfer, created = PartsTransfer.objects.update_or_create(
                    id=trf_id,
                    defaults={
                        "from_brn_id_id": from_brn,
                        "to_brn_id_id": to_brn,
                        "emp_id_id": emp_id if emp_id and Employee.objects.filter(emp_id=emp_id).exists() else None,
                        "date_created": self._safe_datetime(getattr(trf, "date_create", None)),
                        "date_shipped": self._safe_datetime(getattr(trf, "date_sent", None)),
                        "date_received": self._safe_datetime(getattr(trf, "date_accept", None)),
                        "status": self._safe_str(getattr(trf, "status", None)),
                        "total_cost": self._safe_decimal(0),  # Need to calculate from items
                    },
                )
                count += 1

                if include_items:
                    self._sync_parts_transfer_items(trf_id)

            except Exception as e:
                logger.error(f"Error syncing parts transfer {trf.id}: {e}")

        logger.info(f"Synced {count} parts transfers")
        return count

    def _sync_parts_transfer_items(self, trf_id: str):
        """Sync items for a parts transfer"""
        where_items = f'TrfId eq "{trf_id}"'
        items_data = self.client.search_parts_transfer_items(where=where_items, limit=1000)

        for item in items_data:
            try:
                PartsTransferItem.objects.update_or_create(
                    transfer_id=trf_id,
                    line_num=int(item.id) if item.id else 0,
                    defaults={
                        "part_number": self._safe_str(getattr(item, "pt_itm_sent", None)) or "",
                        "description": self._safe_str(getattr(item, "reason", None)),
                        "qty_transferred": self._safe_decimal(getattr(item, "qty_sent", 0)),
                        "unit_cost": self._safe_decimal(getattr(item, "amt_cost", 0)),
                        "total_cost": self._safe_decimal(getattr(item, "amt_cost", 0)),
                    },
                )
            except Exception as e:
                logger.error(f"Error syncing transfer item for {trf_id}: {e}")
