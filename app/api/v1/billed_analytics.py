# app/api/v1/billed_analytics.py
"""
API endpoints for billed service order analytics.
Provides profit breakdown by revenue source for invoiced orders.
"""
from __future__ import annotations

import logging
from datetime import date
from typing import Optional

from fastapi import APIRouter, Depends, Query

from app.deps import get_excede_gateway, get_redis_cache
from app.infrastructure.excede_client import ExcedeGateway
from app.services.redis_cache_service import RedisCacheService
from app.schemas.billed_analytics import (
    BilledAnalyticsRequest,
    BilledAnalyticsResponse,
)
from app.services.billed_analytics_service import BilledAnalyticsService

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/billed-analytics", tags=["billed-analytics"])


@router.get("/branch/{branch_id}", response_model=BilledAnalyticsResponse)
def get_branch_analytics(
    branch_id: str,
    date_end: Optional[date] = Query(None, description="End date (defaults to today)"),
    weeks_back: int = Query(13, ge=1, le=52, description="Number of weeks to look back"),
    include_estimates: bool = Query(False, description="Include estimates"),
    gateway: ExcedeGateway = Depends(get_excede_gateway),
    redis_cache: RedisCacheService = Depends(get_redis_cache),
) -> BilledAnalyticsResponse:
    """
    Get billed service order analytics for a branch.

    Returns profit breakdown by revenue source (labor, parts, sublet, etc.)
    for service orders with a non-null DateInvoice.

    **Features:**
    - Current week vs previous week comparison
    - Historical week-over-week trends
    - Profit breakdown by category (labor, parts, sublet, misc, supplies, diagnostic)
    - Branch-specific profit goals
    - Service order counts

    **Profit Calculations:**
    - Labor Profit = AmtLabor - AmtCostLabor
    - Parts Profit = AmtParts - AmtCostParts
    - Sublet Profit = AmtSublet - AmtCostSublet
    - Misc Profit = AmtMisc - AmtCostMisc
    - Supplies Profit = AmtSupplies (no cost tracked)
    - Diagnostic Profit = AmtDiagnostic (no cost tracked)
    - Total Profit = AmtSubtotal - AmtCostSubtotal

    **Time Periods:**
    - Weeks run Monday through Sunday
    - Current week includes ref_date
    - Historical data goes back `weeks_back` weeks

    **Parameters:**
    - `branch_id`: Branch ID to analyze
    - `date_end`: Reference date (defaults to today)
    - `weeks_back`: Number of historical weeks (1-52, default 13)
    - `include_estimates`: Include Estimate=1 orders (default False)
    """
    # Check cache for standard request (date_end=None, weeks_back=13, include_estimates=False)
    if date_end is None and weeks_back == 13 and not include_estimates:
        cache_key = f"billed_analytics:branch:{branch_id}"
        cached = redis_cache.get(cache_key)
        if cached:
            logger.info(f"[{branch_id}] Returning cached billed analytics")
            return cached

    # Cache miss or non-standard request - fetch fresh
    logger.info(f"[{branch_id}] Cache miss - generating fresh billed analytics")
    service = BilledAnalyticsService(gateway)

    request = BilledAnalyticsRequest(
        branch_id=branch_id,
        date_end=date_end,
        weeks_back=weeks_back,
        include_estimates=include_estimates,
    )

    return service.generate_analytics(request)


@router.get("/branch/{branch_id}/goal", response_model=dict)
def get_branch_goal(
    branch_id: str,
    gateway: ExcedeGateway = Depends(get_excede_gateway),
) -> dict:
    """Get the weekly profit goal for a branch."""
    service = BilledAnalyticsService(gateway)
    goal = service.get_branch_goal(branch_id)

    return {
        "branch_id": branch_id,
        "goal_amount": goal,
        "has_goal": goal is not None,
    }


@router.put("/branch/{branch_id}/goal", response_model=dict)
def set_branch_goal(
    branch_id: str,
    goal_amount: float = Query(..., description="Weekly profit goal amount"),
    gateway: ExcedeGateway = Depends(get_excede_gateway),
) -> dict:
    """Set the weekly profit goal for a branch."""
    service = BilledAnalyticsService(gateway)
    service.set_branch_goal(branch_id, goal_amount)

    return {
        "branch_id": branch_id,
        "goal_amount": goal_amount,
        "message": "Goal updated successfully",
    }
