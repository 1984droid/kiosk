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

    # ==================== Employee & Customer Fetching ====================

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
        Get bill customer IDs for an employee.
        Returns set of BillCusId values.
        """
        from excede_sdk.excede_api_client.models.db_search_criteria import DbSearchCriteria

        # Try string equality first
        where = f'EmpId == "{emp_id}"'
        criteria = DbSearchCriteria(where=where, limit=500)

        links = self._gateway._client.dispatch(
            "excede_sdk.excede_api_client.api.customer_employee.post_api_search_customer_employee",
            body=criteria
        )

        cus_ids: Set[str] = set()
        if isinstance(links, dict):
            items = links.get("Items") or []
            for item in items:
                if isinstance(item, dict):
                    cid = str(item.get("CusId") or "").strip()
                    if cid:
                        cus_ids.add(cid)

        if not cus_ids:
            logger.debug(f"No customers found for employee {emp_id}")
            return set()

        # Resolve each customer to its BillCusId
        bill_ids: Set[str] = set()
        for cid in cus_ids:
            try:
                customer = self._gateway._client.dispatch(
                    "excede_sdk.excede_api_client.api.customer.get_api_customer_cus_id",
                    cus_id=cid
                )
                if isinstance(customer, dict):
                    bill = str(customer.get("BillCusId") or "").strip()
                    bill_ids.add(bill or cid)
                else:
                    bill = str(getattr(customer, 'bill_cus_id', '') or '').strip()
                    bill_ids.add(bill or cid)
            except Exception as e:
                logger.warning(f"Failed to resolve customer {cid}: {e}")
                bill_ids.add(cid)

        logger.debug(f"Employee {emp_id} has {len(bill_ids)} bill customers")
        return bill_ids

    # ==================== Data Fetching ====================

    def _fetch_parts_sales(
        self,
        bill_ids: Set[str],
        start: datetime,
        end_excl: datetime,
        posted_only: bool = True
    ) -> List[dict]:
        """Fetch parts orders (PTSLS) for given customers and date range."""
        from excede_sdk.excede_api_client.models.db_search_criteria import DbSearchCriteria

        if not bill_ids:
            return []

        # Build WHERE clause
        posted_clause = "Posted == 1" if posted_only else "true"
        ids_clause = " or ".join([f'BillCusId == "{bid}"' for bid in sorted(bill_ids)[:50]])  # Limit to 50 to avoid huge queries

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

            if isinstance(result, dict):
                return result.get("Items") or []
            return []
        except Exception as e:
            logger.error(f"Failed to fetch parts sales: {e}")
            return []

    def _fetch_service_sales(
        self,
        bill_ids: Set[str],
        start: datetime,
        end_excl: datetime,
        posted_only: bool = True
    ) -> List[dict]:
        """Fetch service order headers (SVSLS) for given customers and date range."""
        if not bill_ids:
            return []

        posted_clause = "Posted == 1" if posted_only else "true"
        ids_clause = " or ".join([f'BillCusId == "{bid}"' for bid in sorted(bill_ids)[:50]])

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
                "BrnId": getattr(h, 'brn_id', ''),
                "AmtParts": getattr(h, 'amt_parts', 0.0),
                "AmtLabor": getattr(h, 'amt_labor', 0.0),
                "AmtCostParts": getattr(h, 'amt_cost_parts', 0.0),
            })

        return result

    # ==================== Aggregation ====================

    def _aggregate_for_emp_month(
        self,
        emp: EmployeeBase,
        bill_ids: Set[str],
        start: datetime,
        end: datetime,
        branch_201: str = BRANCH_201,
        posted_only: bool = True
    ) -> Tuple[float, float, float, float, float, float, int]:
        """
        Aggregate sales for one employee for one month.

        Returns: (parts201, partsOther, labor201, laborOther, cost201, costOther, customer_count)
        """
        if not bill_ids:
            return (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0)

        end_excl = end + timedelta(days=1)

        pts = self._fetch_parts_sales(bill_ids, start, end_excl, posted_only)
        svh = self._fetch_service_sales(bill_ids, start, end_excl, posted_only)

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
        """Generate sales-by-salesman report (monthly breakout)."""
        logger.info(f"Generating sales-by-salesman report: {request.start_date} to {request.end_date}")

        salesmen = self._get_salesmen(request.roles)
        rows: List[SalesBySalesmanRow] = []

        # Iterate by month
        for month_start, month_end in self._month_iter(request.start_date, request.end_date):
            for emp in salesmen:
                bill_ids = self._get_emp_customers(emp.emp_id)

                p201, p_oth, l201, l_oth, c201, c_oth, custs = self._aggregate_for_emp_month(
                    emp, bill_ids, month_start, month_end, request.branch_201, request.posted_only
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
        """Generate sales-by-customer report (per employee, per customer, per month)."""
        logger.info(f"Generating sales-by-customer report: {request.start_date} to {request.end_date}")

        salesmen = self._get_salesmen(request.roles)
        rows: List[SalesByCustomerRow] = []

        # Iterate by month
        for month_start, month_end in self._month_iter(request.start_date, request.end_date):
            for emp in salesmen:
                bill_ids = self._get_emp_customers(emp.emp_id)

                if not bill_ids:
                    continue

                # Aggregate by customer
                end_excl = month_end + timedelta(days=1)
                pts = self._fetch_parts_sales(bill_ids, month_start, end_excl, request.posted_only)
                svh = self._fetch_service_sales(bill_ids, month_start, end_excl, request.posted_only)

                # Accumulate by customer
                by_customer: Dict[str, List[float]] = {}  # bill_id -> [p201, poth, l201, loth, c201, coth]

                for p in pts:
                    bill = str(p.get('BillCusId') or '').strip()
                    if not bill:
                        continue
                    brn = str(p.get('BrnId') or '').strip()
                    rev = float(p.get('AmtSubtotal') or 0)
                    cst = float(p.get('AmtCost') or 0)

                    if bill not in by_customer:
                        by_customer[bill] = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]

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

                    if bill not in by_customer:
                        by_customer[bill] = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]

                    if brn == request.branch_201:
                        by_customer[bill][0] += r_parts  # parts201
                        by_customer[bill][2] += r_labor  # labor201
                        by_customer[bill][4] += c_parts  # cost201
                    else:
                        by_customer[bill][1] += r_parts  # partsOther
                        by_customer[bill][3] += r_labor  # laborOther
                        by_customer[bill][5] += c_parts  # costOther

                # Create rows for each customer
                for bill_id, (p201, poth, l201, loth, c201, coth) in by_customer.items():
                    # Get customer name
                    customer_name = self._get_customer_name(bill_id)

                    row = SalesByCustomerRow(
                        period_start=month_start.strftime('%Y-%m-%d'),
                        period_end=month_end.strftime('%Y-%m-%d'),
                        emp_id=emp.emp_id,
                        emp_name=emp.name,
                        emp_role=emp.role,
                        bill_cus_id=bill_id,
                        customer_name=customer_name,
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

    def _get_customer_name(self, cus_id: str) -> str:
        """Get customer display name."""
        try:
            customer = self._gateway._client.dispatch(
                "excede_sdk.excede_api_client.api.customer.get_api_customer_cus_id",
                cus_id=cus_id
            )
            if isinstance(customer, dict):
                name = customer.get("Name") or customer.get("CusName") or customer.get("BillName")
                if name:
                    return str(name).strip()
            else:
                name = getattr(customer, 'name', '') or getattr(customer, 'cus_name', '')
                if name:
                    return str(name).strip()
        except Exception as e:
            logger.warning(f"Failed to get customer name for {cus_id}: {e}")

        return cus_id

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
            'bill_cus_id', 'customer_name', 'custs',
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
