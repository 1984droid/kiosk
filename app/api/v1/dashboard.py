# app/api/v1/dashboard.py
from datetime import date

from fastapi import APIRouter, Depends, Query

from app.core.security import get_api_key
from app.deps import get_dashboard_service
from app.schemas.dashboard import DashboardSummary, WipDashboard
from app.services.dashboard_service import DashboardService
from app.schemas.labor import WorkOrderLaborSummary

router = APIRouter(dependencies=[Depends(get_api_key)])


@router.get("/service", response_model=DashboardSummary)
def get_service_dashboard(
    branch_id: str | None = Query(default=None),
    service: DashboardService = Depends(get_dashboard_service),
) -> DashboardSummary:
    return service.get_service_dashboard(branch_id=branch_id)


@router.get("/department/{department_id}/jobs", response_model=WipDashboard)
def get_department_wip(
    department_id: str,
    service: DashboardService = Depends(get_dashboard_service),
) -> WipDashboard:
    # We’re treating department_id as the branch_id filter for WIP
    return service.get_service_wip(branch_id=department_id)


@router.get("/workorders/{work_order}/labor", response_model=WorkOrderLaborSummary)
def get_workorder_labor(
    work_order: str,
    service: DashboardService = Depends(get_dashboard_service),
) -> WorkOrderLaborSummary:
    return service.get_work_order_labor(sls_id=work_order)