# app/services/billed_analytics_service.py
"""
Service for billed service order analytics.
Calculates profit breakdowns by revenue source for invoiced orders.
"""
from __future__ import annotations

import json
import logging
from datetime import datetime, date, timedelta
from pathlib import Path
from typing import List, Optional, Dict
from collections import defaultdict

from app.infrastructure.excede_client import ExcedeGateway
from app.schemas.billed_analytics import (
    BilledAnalyticsRequest,
    BilledAnalyticsResponse,
    PeriodAnalytics,
    ProfitBreakdown,
    WeekOverWeekComparison,
    BranchGoals,
    LaborBreakdownByType,
    DailyBreakdown,
)

logger = logging.getLogger(__name__)


class BilledAnalyticsService:
    """Service for generating billed service order analytics."""

    def __init__(self, gateway: ExcedeGateway):
        self._gateway = gateway
        self._goals_cache: Optional[Dict] = None
        self._goals_file = Path(__file__).parent.parent.parent / "config" / "branch_goals.json"

    def _load_goals(self) -> Dict:
        """Load goals from JSON file with caching."""
        if self._goals_cache is None:
            try:
                if self._goals_file.exists():
                    with open(self._goals_file, 'r') as f:
                        data = json.load(f)
                        self._goals_cache = data.get('branches', {})
                        logger.info(f"Loaded goals for {len(self._goals_cache)} branches")
                else:
                    logger.warning(f"Goals file not found: {self._goals_file}")
                    self._goals_cache = {}
            except Exception as e:
                logger.error(f"Failed to load goals file: {e}")
                self._goals_cache = {}
        return self._goals_cache

    def get_branch_goals(self, branch_id: str) -> Optional[BranchGoals]:
        """Get the goals for a branch from JSON config."""
        goals_data = self._load_goals()
        branch_data = goals_data.get(branch_id)

        if branch_data:
            return BranchGoals(
                weekly_labor_break_even=branch_data.get('weekly_labor_break_even'),
                weekly_labor_goal=branch_data.get('weekly_labor_goal'),
                weekly_total_break_even=branch_data.get('weekly_total_break_even'),
                weekly_total_goal=branch_data.get('weekly_total_goal'),
            )
        return None

    @staticmethod
    def _get_week_bounds(ref_date: date, weeks_back: int = 0) -> tuple[date, date]:
        """
        Get Monday-Sunday bounds for a week.

        Args:
            ref_date: Reference date
            weeks_back: How many weeks back from ref_date (0 = week containing ref_date)

        Returns:
            (monday, sunday) as dates
        """
        # Find Monday of the week containing ref_date
        days_since_monday = ref_date.weekday()  # 0=Monday, 6=Sunday
        monday = ref_date - timedelta(days=days_since_monday)

        # Go back additional weeks
        monday = monday - timedelta(weeks=weeks_back)
        sunday = monday + timedelta(days=6)

        return monday, sunday

    @staticmethod
    def _format_period_label(start: date, end: date, is_current: bool = False, is_previous: bool = False) -> str:
        """Format a human-readable period label."""
        # Use platform-independent date formatting
        month = start.strftime('%b')
        day = start.day  # Gets day without leading zero

        if is_current:
            return f"Current Week — {month} {day}"
        elif is_previous:
            return f"Previous Week — {month} {day}"
        else:
            weekday = start.strftime('%a')
            return f"{weekday} {start.month}/{day}"

    def _fetch_billed_orders(
        self,
        branch_id: str,
        start: date,
        end: date,
        include_estimates: bool = False
    ) -> List[dict]:
        """
        Fetch service orders with non-null DateInvoice in the given range.

        Args:
            branch_id: Branch to filter
            start: Start date (inclusive)
            end: End date (inclusive)
            include_estimates: Whether to include Estimate=1 orders

        Returns:
            List of service order header dicts
        """
        from excede_sdk.excede_api_client.models.db_search_criteria import DbSearchCriteria

        # Build WHERE clause
        start_dt = datetime.combine(start, datetime.min.time())
        end_dt = datetime.combine(end, datetime.max.time())

        estimate_clause = "" if include_estimates else " and Estimate eq 0"

        where = (
            f'BrnId eq "{branch_id}" and '
            f'DateInvoice ge DateTime({start_dt.year},{start_dt.month},{start_dt.day}) and '
            f'DateInvoice le DateTime({end_dt.year},{end_dt.month},{end_dt.day})'
            f'{estimate_clause}'
        )

        logger.debug(f"Fetching billed orders: {where}")

        try:
            criteria = DbSearchCriteria(where=where, limit=5000)
            headers = self._gateway.search_service_order_headers(where=where, limit=5000)

            result = []
            for h in headers:
                result.append({
                    "Id": getattr(h, 'id', ''),
                    "BrnId": getattr(h, 'brn_id', ''),
                    "SlsTypId": getattr(h, 'sls_typ_id', '') or '',
                    "DateInvoice": getattr(h, 'date_invoice', None),
                    "AmtSubtotal": getattr(h, 'amt_subtotal', 0.0) or 0.0,
                    "AmtParts": getattr(h, 'amt_parts', 0.0) or 0.0,
                    "AmtLabor": getattr(h, 'amt_labor', 0.0) or 0.0,
                    "AmtSublet": getattr(h, 'amt_sublet', 0.0) or 0.0,
                    "AmtMisc": getattr(h, 'amt_misc', 0.0) or 0.0,
                    "AmtSupplies": getattr(h, 'amt_supplies', 0.0) or 0.0,
                    "AmtDiagnostic": getattr(h, 'amt_diagnostic', 0.0) or 0.0,
                    "AmtCostParts": getattr(h, 'amt_cost_parts', 0.0) or 0.0,
                    "AmtCostSublet": getattr(h, 'amt_cost_sublet', 0.0) or 0.0,
                    "AmtCostMisc": getattr(h, 'amt_cost_misc', 0.0) or 0.0,
                })

            logger.info(f"Found {len(result)} billed orders for {branch_id} from {start} to {end}")
            return result

        except Exception as e:
            logger.error(f"Failed to fetch billed orders: {e}", exc_info=True)
            return []

    def _calculate_breakdown(self, orders: List[dict]) -> ProfitBreakdown:
        """Calculate profit breakdown from service order data."""
        breakdown = ProfitBreakdown()

        for order in orders:
            # Labor (no cost to hide wages)
            breakdown.labor_revenue += order["AmtLabor"]

            # Parts
            breakdown.parts_revenue += order["AmtParts"]
            breakdown.parts_cost += order["AmtCostParts"]

            # Sublet
            breakdown.sublet_revenue += order["AmtSublet"]
            breakdown.sublet_cost += order["AmtCostSublet"]

            # Misc
            breakdown.misc_revenue += order["AmtMisc"]
            breakdown.misc_cost += order["AmtCostMisc"]

            # Supplies (typically no cost tracked)
            breakdown.supplies_revenue += order["AmtSupplies"]
            # supplies_cost remains 0

            # Diagnostic (typically no cost tracked)
            breakdown.diagnostic_revenue += order["AmtDiagnostic"]
            # diagnostic_cost remains 0

            # Totals (exclude labor cost from total cost)
            breakdown.total_revenue += order["AmtSubtotal"]
            # Total cost = parts + sublet + misc (NO labor cost)
            breakdown.total_cost += order["AmtCostParts"] + order["AmtCostSublet"] + order["AmtCostMisc"]

        # Calculate profits
        # Labor profit = full revenue (no cost deducted)
        breakdown.labor_profit = breakdown.labor_revenue
        breakdown.parts_profit = breakdown.parts_revenue - breakdown.parts_cost
        breakdown.sublet_profit = breakdown.sublet_revenue - breakdown.sublet_cost
        breakdown.misc_profit = breakdown.misc_revenue - breakdown.misc_cost
        breakdown.supplies_profit = breakdown.supplies_revenue - breakdown.supplies_cost
        breakdown.diagnostic_profit = breakdown.diagnostic_revenue - breakdown.diagnostic_cost
        breakdown.total_profit = breakdown.total_revenue - breakdown.total_cost

        breakdown.service_order_count = len(orders)

        # Round all values to 2 decimals
        for field in breakdown.model_fields:
            value = getattr(breakdown, field)
            if isinstance(value, float):
                setattr(breakdown, field, round(value, 2))

        return breakdown

    def _calculate_labor_by_type(self, orders: List[dict]) -> List[LaborBreakdownByType]:
        """Calculate labor breakdown by service order type (SlsTypId)."""
        type_data: Dict[str, Dict] = defaultdict(lambda: {'labor_revenue': 0.0, 'count': 0})

        for order in orders:
            sls_typ_id = order.get("SlsTypId", "").strip()
            if not sls_typ_id:
                sls_typ_id = "Unknown"

            labor = order.get("AmtLabor", 0.0)
            if labor > 0:
                type_data[sls_typ_id]['labor_revenue'] += labor
                type_data[sls_typ_id]['count'] += 1

        # Convert to list and sort by revenue (descending)
        result = []
        for sls_typ_id, data in type_data.items():
            if data['labor_revenue'] > 0:
                result.append(LaborBreakdownByType(
                    sls_typ_id=sls_typ_id,
                    sls_typ_name=None,  # Could look up from meta service if needed
                    labor_revenue=round(data['labor_revenue'], 2),
                    service_order_count=data['count']
                ))

        result.sort(key=lambda x: x.labor_revenue, reverse=True)
        return result

    def _calculate_daily_breakdown(self, orders: List[dict], week_start: date, week_end: date) -> List[DailyBreakdown]:
        """
        Calculate daily breakdown for the current week.
        Groups orders by DateInvoice day.

        Args:
            orders: List of order dicts with DateInvoice
            week_start: Start of week (Monday)
            week_end: End of week (Sunday)

        Returns:
            List of DailyBreakdown objects, one per day of week (Mon-Sun)
        """
        # Initialize data structure for each day of the week
        daily_data: Dict[int, Dict] = {}  # day_of_week -> data

        for i in range(7):  # 0=Monday, 6=Sunday
            day_date = week_start + timedelta(days=i)
            daily_data[i] = {
                'day_date': day_date,
                'labor_profit': 0.0,
                'total_profit': 0.0,
                'count': 0
            }

        # Group orders by invoice date
        for order in orders:
            date_invoice = order.get("DateInvoice")
            if date_invoice:
                # Convert to date if datetime
                if isinstance(date_invoice, datetime):
                    invoice_date = date_invoice.date()
                else:
                    invoice_date = date_invoice

                # Check if within this week
                if week_start <= invoice_date <= week_end:
                    # Calculate day of week (0=Monday)
                    day_of_week = invoice_date.weekday()

                    # Calculate profits for this order
                    labor = order.get("AmtLabor", 0.0)
                    total_revenue = order.get("AmtSubtotal", 0.0)
                    total_cost = (order.get("AmtCostParts", 0.0) +
                                 order.get("AmtCostSublet", 0.0) +
                                 order.get("AmtCostMisc", 0.0))

                    daily_data[day_of_week]['labor_profit'] += labor
                    daily_data[day_of_week]['total_profit'] += (total_revenue - total_cost)
                    daily_data[day_of_week]['count'] += 1

        # Convert to list of DailyBreakdown objects
        result = []
        for day_of_week in range(7):
            data = daily_data[day_of_week]
            result.append(DailyBreakdown(
                day_of_week=day_of_week,
                day_date=data['day_date'],
                labor_profit=round(data['labor_profit'], 2),
                total_profit=round(data['total_profit'], 2),
                service_order_count=data['count']
            ))

        return result

    def generate_analytics(self, request: BilledAnalyticsRequest) -> BilledAnalyticsResponse:
        """
        Generate billed service order analytics.

        Args:
            request: Analytics request parameters

        Returns:
            Analytics response with current week, previous week, and historical data
        """
        logger.info(f"Generating billed analytics for branch {request.branch_id}")

        ref_date = request.date_end or date.today()

        # ========================================================================
        # OPTIMIZATION: Fetch all orders in ONE API call instead of 15 separate calls
        # ========================================================================
        # Calculate the full date range needed (from oldest week to current week)
        oldest_week_start, _ = self._get_week_bounds(ref_date, weeks_back=request.weeks_back - 1)
        current_start, current_end = self._get_week_bounds(ref_date, weeks_back=0)

        # Single API call to fetch ALL orders for the entire range
        logger.info(f"Fetching orders from {oldest_week_start} to {current_end} (1 API call instead of {request.weeks_back + 2})")
        all_orders = self._fetch_billed_orders(
            request.branch_id, oldest_week_start, current_end, request.include_estimates
        )
        logger.info(f"Fetched {len(all_orders)} total orders, now filtering in memory")

        # Helper function to filter orders by date range
        def filter_orders_by_date(orders: List[dict], start: date, end: date) -> List[dict]:
            """Filter orders where DateInvoice falls within [start, end]."""
            filtered = []
            for order in orders:
                date_invoice = order.get("DateInvoice")
                if date_invoice:
                    # Convert to date if datetime
                    if isinstance(date_invoice, datetime):
                        invoice_date = date_invoice.date()
                    else:
                        invoice_date = date_invoice

                    if start <= invoice_date <= end:
                        filtered.append(order)
            return filtered

        # Current week (filter from all_orders)
        current_orders = filter_orders_by_date(all_orders, current_start, current_end)
        current_breakdown = self._calculate_breakdown(current_orders)
        current_labor_by_type = self._calculate_labor_by_type(current_orders)
        current_daily_breakdown = self._calculate_daily_breakdown(current_orders, current_start, current_end)
        current_week = PeriodAnalytics(
            period_label=self._format_period_label(current_start, current_end, is_current=True),
            period_start=current_start,
            period_end=current_end,
            branch_id=request.branch_id,
            breakdown=current_breakdown,
            labor_by_type=current_labor_by_type,
            daily_breakdown=current_daily_breakdown,
        )

        # Previous week (filter from all_orders)
        prev_start, prev_end = self._get_week_bounds(ref_date, weeks_back=1)
        prev_orders = filter_orders_by_date(all_orders, prev_start, prev_end)
        prev_breakdown = self._calculate_breakdown(prev_orders)
        prev_labor_by_type = self._calculate_labor_by_type(prev_orders)
        previous_week = PeriodAnalytics(
            period_label=self._format_period_label(prev_start, prev_end, is_previous=True),
            period_start=prev_start,
            period_end=prev_end,
            branch_id=request.branch_id,
            breakdown=prev_breakdown,
            labor_by_type=prev_labor_by_type,
        )

        # Historical weeks (filter from all_orders)
        weeks: List[PeriodAnalytics] = []
        for i in range(request.weeks_back - 1, -1, -1):  # Reverse to get oldest to newest
            week_start, week_end = self._get_week_bounds(ref_date, weeks_back=i)
            week_orders = filter_orders_by_date(all_orders, week_start, week_end)
            week_breakdown = self._calculate_breakdown(week_orders)
            week_labor_by_type = self._calculate_labor_by_type(week_orders)
            week_analytics = PeriodAnalytics(
                period_label=self._format_period_label(week_start, week_end),
                period_start=week_start,
                period_end=week_end,
                branch_id=request.branch_id,
                breakdown=week_breakdown,
                labor_by_type=week_labor_by_type,
            )
            weeks.append(week_analytics)

        week_over_week = WeekOverWeekComparison(weeks=weeks)

        # Get branch goals from JSON config
        goals = self.get_branch_goals(request.branch_id)

        return BilledAnalyticsResponse(
            current_week=current_week,
            previous_week=previous_week,
            week_over_week=week_over_week,
            goals=goals,
            generated_at=datetime.utcnow(),
        )
