from datetime import datetime
from pydantic import BaseModel


class LaborPunch(BaseModel):
    punch_id: int
    item_id: int
    emp_id: str | None
    emp_name: str | None

    description: str | None = None
    reason: str | None = None

    start: datetime | None = None
    end: datetime | None = None
    minutes: int | None = None
    hours_type: int | None = None
    cost_hours: float | None = None

    update_emp_id: str | None = None
    update_emp_name: str | None = None
    date_update: datetime | None = None


class OperationLaborSummary(BaseModel):
    sls_id: str
    ops_id: int
    operation_code: str | None = None
    operation_description: str | None = None

    tech_ids: list[str]
    tech_count: int

    total_minutes: int
    total_hours: float

    punches: list[LaborPunch]


class WorkOrderLaborSummary(BaseModel):
    work_order: str
    branch_id: str

    fleet_unit_id: str | None = None
    unit_id: str | None = None
    vin: str | None = None
    customer_name: str | None = None

    advisor_id: str | None = None
    advisor_name: str | None = None

    total_minutes: int
    total_hours: float

    total_flat_hours: float
    total_actual_hours: float

    tech_count: int

    operations: list[OperationLaborSummary]
