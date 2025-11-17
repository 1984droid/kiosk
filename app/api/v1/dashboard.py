# app/api/v1/dashboard.py
from datetime import date

from fastapi import APIRouter, Depends, Query

from app.core.security import get_api_key
from app.deps import get_dashboard_service
from app.schemas.dashboard import DashboardSummary
from app.services.dashboard_service import DashboardService

router = APIRouter(dependencies=[Depends(get_api_key)])


@router.get("/service", response_model=DashboardSummary)
def get_service_dashboard(
    branch_id: str | None = Query(default=None),
    service: DashboardService = Depends(get_dashboard_service),
) -> DashboardSummary:
    return service.get_service_dashboard(branch_id=branch_id)
