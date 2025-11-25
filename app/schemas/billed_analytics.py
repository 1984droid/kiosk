# app/schemas/billed_analytics.py
"""
DTOs for billed service orders analytics dashboard.
Tracks profit breakdown by revenue source for invoiced service orders.
"""
from __future__ import annotations

from datetime import date, datetime
from typing import Optional, List, Dict
from pydantic import BaseModel, Field


class LaborBreakdownByType(BaseModel):
    """Labor breakdown by service order type (SlsTypId)."""

    sls_typ_id: str = Field(..., description="Service order type ID")
    sls_typ_name: Optional[str] = Field(None, description="Service order type name")
    labor_revenue: float = Field(0.0, description="Labor revenue for this type")
    service_order_count: int = Field(0, description="Number of orders of this type")


class BranchGoals(BaseModel):
    """Branch weekly goals."""

    weekly_labor_break_even: Optional[float] = Field(None, description="Weekly labor break-even amount")
    weekly_labor_goal: Optional[float] = Field(None, description="Weekly labor profit goal")
    weekly_total_break_even: Optional[float] = Field(None, description="Weekly total break-even amount")
    weekly_total_goal: Optional[float] = Field(None, description="Weekly total profit goal")


class ProfitBreakdown(BaseModel):
    """Profit breakdown by revenue category."""

    labor_revenue: float = Field(0.0, description="Labor revenue (AmtLabor)")
    labor_profit: float = Field(0.0, description="Labor profit (same as revenue, cost hidden)")

    parts_revenue: float = Field(0.0, description="Parts revenue (AmtParts)")
    parts_cost: float = Field(0.0, description="Parts cost (AmtCostParts)")
    parts_profit: float = Field(0.0, description="Parts profit")

    sublet_revenue: float = Field(0.0, description="Sublet revenue (AmtSublet)")
    sublet_cost: float = Field(0.0, description="Sublet cost (AmtCostSublet)")
    sublet_profit: float = Field(0.0, description="Sublet profit")

    misc_revenue: float = Field(0.0, description="Misc revenue (AmtMisc)")
    misc_cost: float = Field(0.0, description="Misc cost (AmtCostMisc)")
    misc_profit: float = Field(0.0, description="Misc profit")

    supplies_revenue: float = Field(0.0, description="Shop supplies revenue (AmtSupplies)")
    supplies_cost: float = Field(0.0, description="Shop supplies cost (assumed 0)")
    supplies_profit: float = Field(0.0, description="Shop supplies profit")

    diagnostic_revenue: float = Field(0.0, description="Diagnostic revenue (AmtDiagnostic)")
    diagnostic_cost: float = Field(0.0, description="Diagnostic cost (assumed 0)")
    diagnostic_profit: float = Field(0.0, description="Diagnostic profit")

    total_revenue: float = Field(0.0, description="Total revenue (AmtSubtotal)")
    total_cost: float = Field(0.0, description="Total cost (AmtCostSubtotal)")
    total_profit: float = Field(0.0, description="Total profit")

    service_order_count: int = Field(0, description="Number of billed service orders")


class DailyBreakdown(BaseModel):
    """Daily profit breakdown within a week."""

    day_of_week: int = Field(..., description="Day of week (0=Monday, 6=Sunday)")
    day_date: date = Field(..., description="Date for this day")
    labor_profit: float = Field(0.0, description="Labor profit for this day")
    total_profit: float = Field(0.0, description="Total profit for this day")
    service_order_count: int = Field(0, description="Number of orders invoiced on this day")


class PeriodAnalytics(BaseModel):
    """Analytics for a specific time period."""

    period_label: str = Field(..., description="Human-readable period label (e.g., 'Current Week', 'Mon 11/20')")
    period_start: date = Field(..., description="Period start date (inclusive)")
    period_end: date = Field(..., description="Period end date (inclusive)")
    branch_id: str = Field(..., description="Branch ID")
    breakdown: ProfitBreakdown = Field(..., description="Profit breakdown for this period")
    labor_by_type: List[LaborBreakdownByType] = Field(default_factory=list, description="Labor breakdown by service order type")
    daily_breakdown: Optional[List[DailyBreakdown]] = Field(None, description="Daily breakdown within the period (only for current week)")


class WeekOverWeekComparison(BaseModel):
    """Comparison data for multiple weeks."""

    weeks: List[PeriodAnalytics] = Field(default_factory=list, description="Weekly data points (oldest to newest)")


class BilledAnalyticsRequest(BaseModel):
    """Request parameters for billed analytics."""

    branch_id: str = Field(..., description="Branch ID to filter by")
    date_end: Optional[date] = Field(None, description="End date (defaults to today)")
    weeks_back: int = Field(13, ge=1, le=52, description="Number of weeks to look back (default 13)")
    include_estimates: bool = Field(False, description="Include estimates (Estimate=1), default False")


class BilledAnalyticsResponse(BaseModel):
    """Response containing billed service order analytics."""

    current_week: PeriodAnalytics = Field(..., description="Current week analytics")
    previous_week: PeriodAnalytics = Field(..., description="Previous week analytics")
    week_over_week: WeekOverWeekComparison = Field(..., description="Historical weekly comparison")
    goals: Optional[BranchGoals] = Field(None, description="Branch goals (if configured)")
    generated_at: datetime = Field(default_factory=datetime.utcnow, description="Response generation timestamp")
