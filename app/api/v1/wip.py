# app/api/v1/wip.py
"""
WIP (Work In Progress) Report API

Endpoints for generating and managing WIP reports.
"""

from fastapi import APIRouter, Depends, Query
from typing import Any

from app.core.security import get_api_key
from app.deps import get_wip_service
from app.services.wip_service import WIPService

router = APIRouter(
    dependencies=[Depends(get_api_key)],
)


@router.get(
    "/data",
    response_model=list[dict[str, Any]],
    summary="Get WIP data for all open service orders",
)
def get_wip_data(
    branch_id: str | None = Query(default=None, description="Filter by branch ID"),
    limit: int = Query(default=500, ge=1, le=1000),
    accurate_tech_counts: bool = Query(
        default=False,
        description="Fetch items to get accurate tech counts (slower)",
    ),
    wip_service: WIPService = Depends(get_wip_service),
) -> list[dict[str, Any]]:
    """
    Get WIP data in format compatible with PDF/CSV generation

    Returns service order data in the format expected by CreatePDFs:
    - Id, DateCreate, DaysSinceUpdate, FleetUntId, Vin, CusName
    - HrsActual, HrsFlat, UniqueEmpIdLbr, AmtSubtotal, AmtParts, AmtLabor
    - BrnId, DateInvoice, SlsTypId

    If accurate_tech_counts is True, this endpoint will fetch items for each
    order to count unique techs (slower but more accurate).
    """
    if accurate_tech_counts:
        return wip_service.fetch_with_accurate_tech_counts(
            branch_id=branch_id,
            limit=limit,
        )
    else:
        return wip_service.fetch_open_orders_summary(
            branch_id=branch_id,
            limit=limit,
        )


@router.get(
    "/stats",
    summary="Get WIP statistics by branch",
)
def get_wip_stats(
    branch_id: str | None = Query(default=None, description="Filter by branch ID"),
    limit: int = Query(default=500, ge=1, le=1000),
    wip_service: WIPService = Depends(get_wip_service),
) -> dict[str, str]:
    """
    Get formatted statistics for WIP reports

    Returns dict mapping branch_id -> statistics text
    Includes an "all" key for overall statistics
    """
    rows = wip_service.fetch_open_orders_summary(
        branch_id=branch_id,
        limit=limit,
    )

    df = wip_service.transform_to_dataframe(rows)
    return wip_service.generate_branch_stats(df)
