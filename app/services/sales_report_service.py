# app/services/sales_report_service.py
"""
Sales reporting service with commission calculations.
Generates sales-by-salesman and sales-by-customer reports.
"""
from __future__ import annotations

import csv
import logging
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Set, Dict, Tuple, Optional

from app.infrastructure.excede_client import ExcedeGateway
from app.schemas.sales_report import (
    SalesBySalesmanRow,
    SalesByCustomerRow,
    EmployeeBase,
    SalesReportRequest,
    SalesReportResponse,
)

logger = logging.getLogger(__name__)

# Constants
BRANCH_201 = "201"  # Special branch for revenue bucketing


class SalesReportService:
    """Service for generating sales reports with commission calculations."""

    def __init__(self, gateway: ExcedeGateway):
        self._gateway = gateway
        self._emp_customer_map: Optional[Dict[str, Set[str]]] = None  # EmpId -> Set[CusId]

    # ==================== Employee & Customer Fetching ====================

    def _load_all_customer_assignments(self) -> Dict[str, Set[str]]:
        """
        Load ALL customer-salesman assignments from COCUSCRM at once.
        Returns: Dict mapping EmpId -> Set[CusId]
        """
        if self._emp_customer_map is not None:
            return self._emp_customer_map

        from excede_sdk.excede_api_client.models.db_search_criteria import DbSearchCriteria

        logger.info("Loading ALL customer-salesman assignments from COCUSCRM...")

        emp_map: Dict[str, Set[str]] = {}
        skip = 0
        limit = 1000
        total = 0

        # Query all COCUSCRM records where EmpId is not empty
        while True:
            where = 'EmpId != null && EmpId != ""'
            criteria = DbSearchCriteria(where=where, limit=limit, skip=skip)

            result = self._gateway._client.dispatch(
                "excede_sdk.excede_api_client.api.customer_employee.post_api_search_customer_employee",
                body=criteria
            )

            page_items = []
            if hasattr(result, 'items') and result.items:
                page_items = result.items
                for item in page_items:
                    emp_id = str(getattr(item, 'emp_id', '') or '').strip()
                    cus_id = str(getattr(item, 'cus_id', '') or '').strip()
                    if emp_id and cus_id:
                        if emp_id not in emp_map:
                            emp_map[emp_id] = set()
                        emp_map[emp_id].add(cus_id)
                        total += 1
            elif isinstance(result, dict):
                items = result.get("Items") or []
                page_items = items
                for item in items:
                    if isinstance(item, dict):
                        emp_id = str(item.get("EmpId") or "").strip()
                        cus_id = str(item.get("CusId") or "").strip()
                        if emp_id and cus_id:
                            if emp_id not in emp_map:
                                emp_map[emp_id] = set()
                            emp_map[emp_id].add(cus_id)
                            total += 1

            if len(page_items) < limit:
                break
            skip += limit

        logger.info(f"Loaded {total} customer assignments for {len(emp_map)} employees")
        self._emp_customer_map = emp_map
        return emp_map

    def _get_salesmen(self, roles: List[int]) -> List[EmployeeBase]:
        """Fetch active employees with specified roles."""
        where_roles = " or ".join([f"Role == {r}" for r in roles])
        where = f"({where_roles}) and Inactive == 0"

        employees = self._gateway.search_employees(where=where, limit=500)

        result: List[EmployeeBase] = []
        for emp in employees:
            emp_id = str(getattr(emp, 'id', '') or '').strip()
            name = str(getattr(emp, 'name', '') or '').strip()
            if not name:
                first = str(getattr(emp, 'name_first', '') or '').strip()
                last = str(getattr(emp, 'name_last', '') or '').strip()
                name = f"{first} {last}".strip() or "(unknown)"
            role = str(getattr(emp, 'role', '') or '').strip()

            if emp_id:
                result.append(EmployeeBase(emp_id=emp_id, name=name, role=role))

        logger.info(f"Found {len(result)} salesmen")
        return result

    def _get_emp_customers(self, emp_id: str) -> Set[str]:
        """
        Get customer IDs for an employee from COCUSCRM.
        Returns set of CusId values (which match SVSLS.BillCusId).
        Uses pre-loaded customer assignment map for efficiency.
        """
        # Load all assignments once
        emp_map = self._load_all_customer_assignments()

        # Get customers for this employee
        cus_ids = emp_map.get(emp_id, set())

        if not cus_ids:
            logger.debug(f"No customers found for employee {emp_id}")
            return set()

        logger.debug(f"Employee {emp_id}: {len(cus_ids)} customers")
        return cus_ids

    # ==================== Data Fetching ====================

    def _fetch_parts_sales(
        self,
        cus_ids: Set[str],
        start: datetime,
        end_excl: datetime,
        posted_only: bool = True
    ) -> List[dict]:
        """Fetch parts orders (PTSLS) for given customers and date range."""
        from excede_sdk.excede_api_client.models.db_search_criteria import DbSearchCriteria

        if not cus_ids:
            return []

        # Build WHERE clause - match PTSLS.BillCusId with COCUSCRM.CusId
        posted_clause = "Posted == 1" if posted_only else "true"
        ids_clause = " or ".join([f'BillCusId == "{cid}"' for cid in sorted(cus_ids)[:50]])  # Limit to 50 to avoid huge queries

        where = (
            f"{posted_clause} and "
            f"DateInvoice >= DateTime({start.year},{start.month},{start.day}) and "
            f"DateInvoice < DateTime({end_excl.year},{end_excl.month},{end_excl.day}) and "
            f"({ids_clause})"
        )

        try:
            criteria = DbSearchCriteria(where=where, limit=1000)
            result = self._gateway._client.dispatch(
                "excede_sdk.excede_api_client.api.part_order.post_api_search_part_order",
                body=criteria
            )

            # Handle PTSLSDbSearchResult object
            if hasattr(result, 'items') and result.items:
                items = []
                for item in result.items:
                    items.append({
                        'BillCusId': getattr(item, 'bill_cus_id', ''),
                        'BrnId': getattr(item, 'brn_id', ''),
                        'AmtSubtotal': getattr(item, 'amt_subtotal', 0.0),
                        'AmtCost': getattr(item, 'amt_cost', 0.0),
                    })
                return items
            # Fallback for dict response
            elif isinstance(result, dict):
                return result.get("Items") or []
            return []
        except Exception as e:
            logger.error(f"Failed to fetch parts sales: {e}")
            return []

    def _fetch_service_sales(
        self,
        cus_ids: Set[str],
        start: datetime,
        end_excl: datetime,
        posted_only: bool = True
    ) -> List[dict]:
        """Fetch service order headers (SVSLS) for given customers and date range."""
        if not cus_ids:
            return []

        posted_clause = "Posted == 1" if posted_only else "true"
        # Match SVSLS.BillCusId with COCUSCRM.CusId
        ids_clause = " or ".join([f'BillCusId == "{cid}"' for cid in sorted(cus_ids)[:50]])

        where = (
            f"{posted_clause} and "
            f"DateInvoice >= DateTime({start.year},{start.month},{start.day}) and "
            f"DateInvoice < DateTime({end_excl.year},{end_excl.month},{end_excl.day}) and "
            f"({ids_clause})"
        )

        headers = self._gateway.search_service_order_headers(where=where, limit=1000)

        result = []
        for h in headers:
            result.append({
                "BillCusId": getattr(h, 'bill_cus_id', ''),
                "BillCusName": getattr(h, 'bill_cus_name', ''),
                "BrnId": getattr(h, 'brn_id', ''),
                "AmtParts": getattr(h, 'amt_parts', 0.0),
                "AmtLabor": getattr(h, 'amt_labor', 0.0),
                "AmtCostParts": getattr(h, 'amt_cost_parts', 0.0),
            })

        return result

    # ==================== Optimized Data Fetching ====================

    def _fetch_all_parts_sales(
        self,
        cus_ids: Set[str],
        start: datetime,
        end_excl: datetime,
        posted_only: bool = True
    ) -> List[dict]:
        """Fetch ALL parts orders for all customers in one batch."""
        from excede_sdk.excede_api_client.models.db_search_criteria import DbSearchCriteria

        if not cus_ids:
            return []

        posted_clause = "Posted == 1" if posted_only else "true"

        # Build WHERE clause without customer ID filtering - fetch everything
        where = (
            f"{posted_clause} and "
            f"DateInvoice >= DateTime({start.year},{start.month},{start.day}) and "
            f"DateInvoice < DateTime({end_excl.year},{end_excl.month},{end_excl.day})"
        )

        all_items = []
        skip = 0
        limit = 5000

        try:
            while True:
                criteria = DbSearchCriteria(where=where, limit=limit, skip=skip)
                result = self._gateway._client.dispatch(
                    "excede_sdk.excede_api_client.api.part_order.post_api_search_part_order",
                    body=criteria
                )

                page_items = []
                total_in_page = 0  # Track total items returned by API, not just filtered

                if hasattr(result, 'items') and result.items:
                    total_in_page = len(result.items)
                    for item in result.items:
                        bill_cus_id = str(getattr(item, 'bill_cus_id', '') or '').strip()
                        # Only include if customer is in our set
                        if bill_cus_id in cus_ids:
                            page_items.append({
                                'BillCusId': bill_cus_id,
                                'BrnId': getattr(item, 'brn_id', ''),
                                'AmtSubtotal': getattr(item, 'amt_subtotal', 0.0),
                                'AmtCost': getattr(item, 'amt_cost', 0.0),
                                'DateInvoice': getattr(item, 'date_invoice', None),
                            })
                elif isinstance(result, dict):
                    items = result.get("Items") or []
                    total_in_page = len(items)
                    for item in items:
                        bill_cus_id = str(item.get("BillCusId") or "").strip()
                        if bill_cus_id in cus_ids:
                            page_items.append({
                                'BillCusId': bill_cus_id,
                                'BrnId': item.get('BrnId', ''),
                                'AmtSubtotal': item.get('AmtSubtotal', 0.0),
                                'AmtCost': item.get('AmtCost', 0.0),
                                'DateInvoice': item.get('DateInvoice', None),
                            })

                all_items.extend(page_items)

                # Check if API returned fewer items than requested (meaning we're at the end)
                if total_in_page == 0 or total_in_page < limit:
                    break

                skip += limit
                logger.info(f"Fetched {len(all_items)} parts orders so far...")

            return all_items
        except Exception as e:
            logger.error(f"Failed to fetch all parts sales: {e}")
            return []

    def _fetch_all_service_sales(
        self,
        cus_ids: Set[str],
        start: datetime,
        end_excl: datetime,
        posted_only: bool = True
    ) -> List[dict]:
        """Fetch ALL service orders for all customers in one batch."""
        if not cus_ids:
            return []

        posted_clause = "Posted == 1" if posted_only else "true"

        where = (
            f"{posted_clause} and "
            f"DateInvoice >= DateTime({start.year},{start.month},{start.day}) and "
            f"DateInvoice < DateTime({end_excl.year},{end_excl.month},{end_excl.day})"
        )

        all_items = []
        skip = 0
        limit = 5000

        try:
            while True:
                headers = self._gateway.search_service_order_headers(where=where, limit=limit, skip=skip)

                total_in_page = len(headers)  # Track total items returned by API
                page_items = []

                for h in headers:
                    bill_cus_id = str(getattr(h, 'bill_cus_id', '') or '').strip()
                    # Only include if customer is in our set
                    if bill_cus_id in cus_ids:
                        page_items.append({
                            "BillCusId": bill_cus_id,
                            "BillCusName": getattr(h, 'bill_cus_name', ''),
                            "BrnId": getattr(h, 'brn_id', ''),
                            "AmtParts": getattr(h, 'amt_parts', 0.0),
                            "AmtLabor": getattr(h, 'amt_labor', 0.0),
                            "AmtCostParts": getattr(h, 'amt_cost_parts', 0.0),
                            "DateInvoice": getattr(h, 'date_invoice', None),
                        })

                all_items.extend(page_items)

                # Check if API returned fewer items than requested (meaning we're at the end)
                if total_in_page == 0 or total_in_page < limit:
                    break

                skip += limit
                logger.info(f"Fetched {len(all_items)} service orders so far...")

            return all_items
        except Exception as e:
            logger.error(f"Failed to fetch all service sales: {e}")
            return []

    def _aggregate_from_cached_data(
        self,
        emp_cus_ids: Set[str],
        all_parts: List[dict],
        all_service: List[dict],
        month_start: datetime,
        month_end_excl: datetime,
        branch_201: str
    ) -> Tuple[float, float, float, float, float, float, int]:
        """Aggregate sales from cached data for one employee for one month."""

        active_customers: Set[str] = set()
        parts201 = parts_other = labor201 = labor_other = 0.0
        cost201 = cost_other = 0.0

        # Filter and aggregate parts
        for p in all_parts:
            bill = p.get('BillCusId', '').strip()
            if bill not in emp_cus_ids:
                continue

            # Check date range
            date_invoice = p.get('DateInvoice')
            if date_invoice:
                if isinstance(date_invoice, str):
                    from dateutil import parser
                    date_invoice = parser.parse(date_invoice)
                # Make timezone-naive for comparison
                if date_invoice.tzinfo is not None:
                    date_invoice = date_invoice.replace(tzinfo=None)
                if not (month_start <= date_invoice < month_end_excl):
                    continue

            brn = str(p.get('BrnId') or '').strip()
            rev = float(p.get('AmtSubtotal') or 0)
            cst = float(p.get('AmtCost') or 0)

            if abs(rev) > 0.01 or abs(cst) > 0.01:
                active_customers.add(bill)

            if brn == branch_201:
                parts201 += rev
                cost201 += cst
            else:
                parts_other += rev
                cost_other += cst

        # Filter and aggregate service
        for h in all_service:
            bill = h.get('BillCusId', '').strip()
            if bill not in emp_cus_ids:
                continue

            # Check date range
            date_invoice = h.get('DateInvoice')
            if date_invoice:
                if isinstance(date_invoice, str):
                    from dateutil import parser
                    date_invoice = parser.parse(date_invoice)
                # Make timezone-naive for comparison
                if date_invoice.tzinfo is not None:
                    date_invoice = date_invoice.replace(tzinfo=None)
                if not (month_start <= date_invoice < month_end_excl):
                    continue

            brn = str(h.get('BrnId') or '').strip()
            r_parts = float(h.get('AmtParts') or 0)
            r_labor = float(h.get('AmtLabor') or 0)
            c_parts = float(h.get('AmtCostParts') or 0)

            if abs(r_parts) > 0.01 or abs(r_labor) > 0.01 or abs(c_parts) > 0.01:
                active_customers.add(bill)

            if brn == branch_201:
                parts201 += r_parts
                labor201 += r_labor
                cost201 += c_parts
            else:
                parts_other += r_parts
                labor_other += r_labor
                cost_other += c_parts

        return (parts201, parts_other, labor201, labor_other, cost201, cost_other, len(active_customers))

    def _filter_by_month(self, items: List[dict], month_start: datetime, month_end_excl: datetime) -> List[dict]:
        """Filter items by month date range."""
        filtered = []
        for item in items:
            date_invoice = item.get('DateInvoice')
            if not date_invoice:
                continue

            if isinstance(date_invoice, str):
                from dateutil import parser
                date_invoice = parser.parse(date_invoice)

            # Make timezone-naive for comparison
            if date_invoice.tzinfo is not None:
                date_invoice = date_invoice.replace(tzinfo=None)

            if month_start <= date_invoice < month_end_excl:
                filtered.append(item)

        return filtered

    # ==================== Aggregation ====================

    def _aggregate_for_emp_month(
        self,
        emp: EmployeeBase,
        cus_ids: Set[str],
        start: datetime,
        end: datetime,
        branch_201: str = BRANCH_201,
        posted_only: bool = True
    ) -> Tuple[float, float, float, float, float, float, int]:
        """
        Aggregate sales for one employee for one month.

        Returns: (parts201, partsOther, labor201, laborOther, cost201, costOther, customer_count)
        """
        if not cus_ids:
            return (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0)

        end_excl = end + timedelta(days=1)

        pts = self._fetch_parts_sales(cus_ids, start, end_excl, posted_only)
        svh = self._fetch_service_sales(cus_ids, start, end_excl, posted_only)

        active_customers: Set[str] = set()
        parts201 = parts_other = labor201 = labor_other = 0.0
        cost201 = cost_other = 0.0

        # Front counter parts (PTSLS)
        for p in pts:
            bill = str(p.get('BillCusId') or '').strip()
            brn = str(p.get('BrnId') or '').strip()
            rev = float(p.get('AmtSubtotal') or 0)
            cst = float(p.get('AmtCost') or 0)

            if not bill:
                continue

            if abs(rev) > 0.01 or abs(cst) > 0.01:
                active_customers.add(bill)

            if brn == branch_201:
                parts201 += rev
                cost201 += cst
            else:
                parts_other += rev
                cost_other += cst

        # Service headers (SVSLS)
        for h in svh:
            bill = str(h.get('BillCusId') or '').strip()
            brn = str(h.get('BrnId') or '').strip()
            r_parts = float(h.get('AmtParts') or 0)
            r_labor = float(h.get('AmtLabor') or 0)
            c_parts = float(h.get('AmtCostParts') or 0)

            if not bill:
                continue

            if abs(r_parts) > 0.01 or abs(r_labor) > 0.01 or abs(c_parts) > 0.01:
                active_customers.add(bill)

            if brn == branch_201:
                parts201 += r_parts
                labor201 += r_labor
                cost201 += c_parts
            else:
                parts_other += r_parts
                labor_other += r_labor
                cost_other += c_parts

        return (parts201, parts_other, labor201, labor_other, cost201, cost_other, len(active_customers))

    # ==================== Report Generation ====================

    def generate_sales_by_salesman(
        self,
        request: SalesReportRequest
    ) -> List[SalesBySalesmanRow]:
        """Generate sales-by-salesman report (monthly breakout) - optimized to fetch all data once."""
        logger.info(f"Generating sales-by-salesman report: {request.start_date} to {request.end_date}")

        salesmen = self._get_salesmen(request.roles)
        rows: List[SalesBySalesmanRow] = []

        # Load all customer assignments once
        logger.info("Loading customer assignments...")
        emp_customer_map = self._load_all_customer_assignments()

        # Collect all customer IDs across all salesmen
        all_cus_ids: Set[str] = set()
        for emp in salesmen:
            cus_ids = emp_customer_map.get(emp.emp_id, set())
            all_cus_ids.update(cus_ids)

        logger.info(f"Total unique customers across all salesmen: {len(all_cus_ids)}")

        # Fetch ALL sales data once for entire date range
        logger.info("Fetching all sales data for entire date range...")
        end_excl = request.end_date + timedelta(days=1)

        all_parts = self._fetch_all_parts_sales(all_cus_ids, request.start_date, end_excl, request.posted_only)
        all_service = self._fetch_all_service_sales(all_cus_ids, request.start_date, end_excl, request.posted_only)

        logger.info(f"Fetched {len(all_parts)} parts orders and {len(all_service)} service orders")

        # Now aggregate by employee and month in memory
        for month_start, month_end in self._month_iter(request.start_date, request.end_date):
            month_end_excl = month_end + timedelta(days=1)

            for emp in salesmen:
                cus_ids = emp_customer_map.get(emp.emp_id, set())

                if not cus_ids:
                    # Still create row with zeros
                    row = SalesBySalesmanRow(
                        period_start=month_start.strftime('%Y-%m-%d'),
                        period_end=month_end.strftime('%Y-%m-%d'),
                        emp_id=emp.emp_id,
                        name=emp.name,
                        role=emp.role,
                        custs=0,
                        parts_201=0.0,
                        parts_other=0.0,
                        labor_201=0.0,
                        labor_other=0.0,
                        cost_parts_201=0.0,
                        cost_parts_other=0.0,
                        commission=0.0,
                    )
                    rows.append(row)
                    continue

                # Filter data for this employee and month
                p201, p_oth, l201, l_oth, c201, c_oth, custs = self._aggregate_from_cached_data(
                    cus_ids, all_parts, all_service, month_start, month_end_excl, request.branch_201
                )

                # Calculate commission
                commission = self._calculate_commission(emp.role_int, p201, p_oth, l201, l_oth)

                row = SalesBySalesmanRow(
                    period_start=month_start.strftime('%Y-%m-%d'),
                    period_end=month_end.strftime('%Y-%m-%d'),
                    emp_id=emp.emp_id,
                    name=emp.name,
                    role=emp.role,
                    custs=custs,
                    parts_201=round(p201, 2),
                    parts_other=round(p_oth, 2),
                    labor_201=round(l201, 2),
                    labor_other=round(l_oth, 2),
                    cost_parts_201=round(c201, 2),
                    cost_parts_other=round(c_oth, 2),
                    commission=round(commission, 2) if commission else None,
                )

                rows.append(row)

            logger.info(f"Processed {month_start:%Y-%m}: {len(salesmen)} employees")

        return rows

    def _calculate_commission(
        self,
        role: int,
        parts201: float,
        parts_other: float,
        labor201: float,
        labor_other: float
    ) -> float:
        """Calculate commission based on role rules."""
        if role == 626:
            return parts_other
        elif role == 612:
            return parts201 + labor_other
        elif role == 620:
            return labor_other
        elif role == 631:
            return parts201
        return 0.0

    def _month_iter(self, start: datetime, end: datetime):
        """Iterate through months between start and end dates."""
        cur = datetime(start.year, start.month, 1)
        end_mo = datetime(end.year, end.month, 1)

        while cur <= end_mo:
            if cur.month == 12:
                nxt = datetime(cur.year + 1, 1, 1)
            else:
                nxt = datetime(cur.year, cur.month + 1, 1)

            month_end = nxt - timedelta(days=1)
            yield cur, month_end
            cur = nxt

    # ==================== CSV Export ====================

    def export_to_csv(
        self,
        rows: List[SalesBySalesmanRow],
        output_path: Path,
        use_pending: bool = True,
        facts_only: bool = True
    ) -> Path:
        """
        Export rows to CSV file.

        Args:
            rows: Report rows to export
            output_path: Target file path
            use_pending: If True, write to .pending first
            facts_only: If True, apply role-based masking and blank zeros

        Returns:
            Path to written file (.pending if use_pending=True)
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        if use_pending:
            actual_path = output_path.with_suffix(output_path.suffix + '.pending')
        else:
            actual_path = output_path

        fieldnames = [
            'period_start', 'period_end', 'emp_id', 'name', 'role', 'custs',
            'parts_201', 'parts_other', 'labor_201', 'labor_other',
            'cost_parts_201', 'cost_parts_other'
        ]

        if not facts_only:
            fieldnames.append('commission')

        with actual_path.open('w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction='ignore')
            writer.writeheader()

            for row in rows:
                if facts_only:
                    row = row.mask_by_role()

                row_dict = row.model_dump()

                # Blank zeros for cleaner Excel display
                for key in ['parts_201', 'parts_other', 'labor_201', 'labor_other', 'cost_parts_201', 'cost_parts_other']:
                    val = row_dict.get(key, 0)
                    if abs(val) < 0.01:
                        row_dict[key] = ''

                writer.writerow(row_dict)

        logger.info(f"Exported {len(rows)} rows to {actual_path}")
        return actual_path

    def generate_sales_by_customer(
        self,
        request: SalesReportRequest
    ) -> List[SalesByCustomerRow]:
        """Generate sales-by-customer report (per employee, per customer, per month) - optimized."""
        logger.info(f"Generating sales-by-customer report: {request.start_date} to {request.end_date}")

        salesmen = self._get_salesmen(request.roles)
        rows: List[SalesByCustomerRow] = []

        # Load all customer assignments once
        logger.info("Loading customer assignments...")
        emp_customer_map = self._load_all_customer_assignments()

        # Collect all customer IDs across all salesmen
        all_cus_ids: Set[str] = set()
        for emp in salesmen:
            cus_ids = emp_customer_map.get(emp.emp_id, set())
            all_cus_ids.update(cus_ids)

        logger.info(f"Total unique customers across all salesmen: {len(all_cus_ids)}")

        # Fetch ALL sales data once for entire date range
        logger.info("Fetching all sales data for entire date range (customer report)...")
        end_excl = request.end_date + timedelta(days=1)

        all_parts = self._fetch_all_parts_sales(all_cus_ids, request.start_date, end_excl, request.posted_only)
        all_service = self._fetch_all_service_sales(all_cus_ids, request.start_date, end_excl, request.posted_only)

        logger.info(f"Fetched {len(all_parts)} parts orders and {len(all_service)} service orders")

        # Iterate by month
        for month_start, month_end in self._month_iter(request.start_date, request.end_date):
            month_end_excl = month_end + timedelta(days=1)

            for emp in salesmen:
                cus_ids = emp_customer_map.get(emp.emp_id, set())

                if not cus_ids:
                    continue

                # Filter cached data for this employee and month
                pts = [p for p in all_parts if p.get('BillCusId', '').strip() in cus_ids]
                svh = [s for s in all_service if s.get('BillCusId', '').strip() in cus_ids]

                # Filter by month
                pts = self._filter_by_month(pts, month_start, month_end_excl)
                svh = self._filter_by_month(svh, month_start, month_end_excl)

                # Accumulate by customer
                # bill_id -> [p201, poth, l201, loth, c201, coth, customer_name]
                by_customer: Dict[str, List] = {}

                # Parts don't have customer names, but we'll collect them from service headers
                for p in pts:
                    bill = str(p.get('BillCusId') or '').strip()
                    if not bill:
                        continue
                    brn = str(p.get('BrnId') or '').strip()
                    rev = float(p.get('AmtSubtotal') or 0)
                    cst = float(p.get('AmtCost') or 0)

                    if bill not in by_customer:
                        by_customer[bill] = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, '']

                    if brn == request.branch_201:
                        by_customer[bill][0] += rev  # parts201
                        by_customer[bill][4] += cst  # cost201
                    else:
                        by_customer[bill][1] += rev  # partsOther
                        by_customer[bill][5] += cst  # costOther

                for h in svh:
                    bill = str(h.get('BillCusId') or '').strip()
                    if not bill:
                        continue
                    brn = str(h.get('BrnId') or '').strip()
                    r_parts = float(h.get('AmtParts') or 0)
                    r_labor = float(h.get('AmtLabor') or 0)
                    c_parts = float(h.get('AmtCostParts') or 0)
                    cus_name = str(h.get('BillCusName') or '').strip()

                    if bill not in by_customer:
                        by_customer[bill] = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, cus_name]
                    elif not by_customer[bill][6] and cus_name:
                        # Set customer name from first header that has one
                        by_customer[bill][6] = cus_name
                    elif by_customer[bill][6] == '' and cus_name:
                        # Update if name was empty
                        by_customer[bill][6] = cus_name

                    if brn == request.branch_201:
                        by_customer[bill][0] += r_parts  # parts201
                        by_customer[bill][2] += r_labor  # labor201
                        by_customer[bill][4] += c_parts  # cost201
                    else:
                        by_customer[bill][1] += r_parts  # partsOther
                        by_customer[bill][3] += r_labor  # laborOther
                        by_customer[bill][5] += c_parts  # costOther

                # Batch lookup customer names for parts-only orders
                missing_names = [cus_id for cus_id, data in by_customer.items() if not data[6]]
                if missing_names:
                    logger.info(f"Looking up {len(missing_names)} customer names in 1 batch API call")
                    try:
                        # Build where clause for batch lookup: Id == "X" || Id == "Y" || ...
                        where_parts = [f'Id == "{cus_id}"' for cus_id in missing_names]
                        where_clause = ' || '.join(where_parts)

                        # Single API call to get all customers at once
                        customers = self._gateway.search_customers(where=where_clause, limit=len(missing_names))

                        # Map results back to customer dict
                        customer_map = {c.id: c.name for c in customers if c and c.id}
                        for cus_id in missing_names:
                            if cus_id in customer_map:
                                by_customer[cus_id][6] = customer_map[cus_id] or f"Unknown ({cus_id})"
                            else:
                                logger.warning(f"No customer found for ID: {cus_id}")
                                by_customer[cus_id][6] = f"Unknown ({cus_id})"
                    except Exception as e:
                        logger.error(f"Error looking up customers in batch: {e}")
                        # Fallback: mark all as unknown
                        for cus_id in missing_names:
                            by_customer[cus_id][6] = f"Error ({cus_id})"

                # Create rows for each customer
                for bill_id, data in by_customer.items():
                    p201, poth, l201, loth, c201, coth, customer_name = data

                    row = SalesByCustomerRow(
                        period_start=month_start.strftime('%Y-%m-%d'),
                        period_end=month_end.strftime('%Y-%m-%d'),
                        emp_id=emp.emp_id,
                        emp_name=emp.name,
                        emp_role=emp.role,
                        bill_cus_id=bill_id,
                        customer_name=customer_name or f"Unknown ({bill_id})",
                        custs=1,
                        parts_201=round(p201, 2),
                        parts_other=round(poth, 2),
                        labor_201=round(l201, 2),
                        labor_other=round(loth, 2),
                        cost_parts_201=round(c201, 2),
                        cost_parts_other=round(coth, 2),
                    )

                    rows.append(row)

            logger.info(f"Processed {month_start:%Y-%m}: {len(salesmen)} employees")

        return rows

    def export_customer_to_csv(
        self,
        rows: List[SalesByCustomerRow],
        output_path: Path,
        use_pending: bool = True,
    ) -> Path:
        """Export customer report to CSV."""
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        if use_pending:
            actual_path = output_path.with_suffix(output_path.suffix + '.pending')
        else:
            actual_path = output_path

        fieldnames = [
            'period_start', 'period_end', 'emp_id', 'emp_name', 'emp_role',
            'customer_name', 'custs',
            'parts_201', 'parts_other', 'labor_201', 'labor_other',
            'cost_parts_201', 'cost_parts_other'
        ]

        with actual_path.open('w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction='ignore')
            writer.writeheader()

            for row in rows:
                row_dict = row.model_dump()

                # Blank zeros
                for key in ['parts_201', 'parts_other', 'labor_201', 'labor_other', 'cost_parts_201', 'cost_parts_other']:
                    val = row_dict.get(key, 0)
                    if abs(val) < 0.01:
                        row_dict[key] = ''

                writer.writerow(row_dict)

        logger.info(f"Exported {len(rows)} customer rows to {actual_path}")
        return actual_path
