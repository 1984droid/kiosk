# app/schemas/dashboard.py
from pydantic import BaseModel


class StatusCounts(BaseModel):
    total_open: int
    waiting_for_parts: int
    in_progress: int
    ready_for_delivery: int


class DashboardSummary(BaseModel):
    branch_id: str | None = None
    status_counts: StatusCounts
    # Expand later: technician utilization, hours sold, etc.
