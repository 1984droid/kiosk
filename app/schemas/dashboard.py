# app/schemas/dashboard.py
from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional

class WipRow(BaseModel):
    # Core identifiers
    work_order: str                 # RO / SLS id
    branch_id: str
    unit_id: str | None = None      # your "unitid" (NOT fleet_unit_id)
    vin: str | None = None
    fleet_unit_id: str | None = None

    # Customer / basic info
    customer_name: str | None = None

    # Dates / aging
    date_created: date | None = None
    date_last_update: date | None = None
    days_since_last_update: int | None = None
    date_promised: date | None = None

    # Hours
    actual_hours: float = 0.0
    flat_hours: float = 0.0

    # Extra flags / derived metrics
    waiting_for_parts: bool = False
    open_workorders_for_unit: int = 0  # across ALL branches


class WipDashboard(BaseModel):
    branch_id: str | None
    as_of: datetime
    rows: list[WipRow]

class StatusCounts(BaseModel):
    total_open: int
    waiting_for_parts: int
    in_progress: int
    ready_for_delivery: int


class DashboardSummary(BaseModel):
    branch_id: str | None = None
    status_counts: StatusCounts
    # Expand later: technician utilization, hours sold, etc.


class JobProgressItem(BaseModel):
    """Individual job/RO on the dashboard"""
    sls_id: str
    customer_name: Optional[str] = None
    vehicle_info: Optional[str] = None  # e.g., "2020 Ford F-150"

    # Hours tracking
    hours_flatrate: float = 0.0
    hours_actual: float = 0.0
    hours_variance: float = 0.0  # actual - flatrate (positive = over, negative = under)

    # Progress
    total_operations: int = 0
    completed_operations: int = 0
    completion_percentage: float = 0.0

    # Status
    status_code: Optional[int] = None
    status_label: Optional[str] = None

    # Timing
    date_open: Optional[datetime] = None
    days_open: Optional[int] = None

    # Financial
    amount_labor: float = 0.0
    amount_parts: float = 0.0
    amount_total: float = 0.0


class DepartmentSummary(BaseModel):
    """Summary statistics for a department/branch"""
    total_jobs: int = 0
    total_hours_flatrate: float = 0.0
    total_hours_actual: float = 0.0
    efficiency_percentage: float = 0.0  # (flatrate/actual) * 100

    completed_operations: int = 0
    total_operations: int = 0
    overall_completion: float = 0.0

    total_labor_amount: float = 0.0


class DepartmentJobsDashboard(BaseModel):
    """Department-level dashboard with job details"""
    branch_id: str
    branch_name: Optional[str] = None

    summary: DepartmentSummary
    jobs: list[JobProgressItem] = []
