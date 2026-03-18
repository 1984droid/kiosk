# app/schemas/sales_report.py
"""
Sales reporting DTOs following Excede_Client patterns.
Handles sales by salesman and customer reports with commission calculations.
"""
from __future__ import annotations
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field, ConfigDict
from enum import Enum


class SalesmanRole(int, Enum):
    """Salesman role codes with commission rules."""
    ROLE_626 = 626  # Commission on PartsOther
    ROLE_612 = 612  # Commission on Parts201 + LaborOther
    ROLE_620 = 620  # Commission on LaborOther only
    ROLE_631 = 631  # Commission on Parts201 only


class ReportPeriod(BaseModel):
    """Date range for a report period."""
    start: datetime
    end: datetime

    @property
    def start_str(self) -> str:
        return self.start.strftime('%Y-%m-%d')

    @property
    def end_str(self) -> str:
        return self.end.strftime('%Y-%m-%d')


class EmployeeBase(BaseModel):
    """Base employee info for reports."""
    model_config = ConfigDict(extra="allow")

    emp_id: str = Field(..., description="Employee ID")
    name: str = Field(..., description="Employee display name")
    role: str = Field(..., description="Employee role code")

    @property
    def role_int(self) -> int:
        """Parse role as integer."""
        try:
            return int(float(self.role))
        except (ValueError, TypeError):
            return -1


class CustomerEmployeeLink(BaseModel):
    """Link between customer and employee (salesman)."""
    model_config = ConfigDict(extra="allow")

    cus_id: str = Field(..., description="Customer ID")
    emp_id: str = Field(..., description="Employee ID")
    bill_cus_id: Optional[str] = Field(None, description="Billing customer ID (resolved)")


class SalesAmounts(BaseModel):
    """Sales revenue amounts bucketed by branch and type."""
    parts_201: float = Field(default=0.0, description="Parts revenue from branch 201")
    parts_other: float = Field(default=0.0, description="Parts revenue from other branches")
    labor_201: float = Field(default=0.0, description="Labor revenue from branch 201")
    labor_other: float = Field(default=0.0, description="Labor revenue from other branches")

    @property
    def total_parts(self) -> float:
        return self.parts_201 + self.parts_other

    @property
    def total_labor(self) -> float:
        return self.labor_201 + self.labor_other

    @property
    def total(self) -> float:
        return self.total_parts + self.total_labor


class CostAmounts(BaseModel):
    """Cost amounts bucketed by branch."""
    cost_parts_201: float = Field(default=0.0, description="Parts cost from branch 201")
    cost_parts_other: float = Field(default=0.0, description="Parts cost from other branches")

    @property
    def total_cost(self) -> float:
        return self.cost_parts_201 + self.cost_parts_other


class CommissionAmounts(BaseModel):
    """Commission calculation based on role rules."""
    role: int
    sales: SalesAmounts
    commission: float = 0.0

    def calculate(self) -> float:
        """
        Calculate commission based on role:
        - 626: PartsOther
        - 612: Parts201 + LaborOther
        - 620: LaborOther only
        - 631: Parts201 only
        """
        if self.role == 626:
            self.commission = self.sales.parts_other
        elif self.role == 612:
            self.commission = self.sales.parts_201 + self.sales.labor_other
        elif self.role == 620:
            self.commission = self.sales.labor_other
        elif self.role == 631:
            self.commission = self.sales.parts_201
        else:
            self.commission = 0.0

        return self.commission


class SalesBySalesmanRow(BaseModel):
    """Single row for sales-by-salesman report."""
    period_start: str
    period_end: str
    emp_id: str
    name: str
    role: str
    custs: int = 0

    # Revenue buckets
    parts_201: float = 0.0
    parts_other: float = 0.0
    labor_201: float = 0.0
    labor_other: float = 0.0

    # Cost buckets
    cost_parts_201: float = 0.0
    cost_parts_other: float = 0.0

    # Calculated
    commission: Optional[float] = None

    def mask_by_role(self) -> 'SalesBySalesmanRow':
        """
        Apply role-based masking to only show relevant fields.
        Returns a new row with masked fields set to None/empty.
        """
        try:
            role_int = int(float(self.role))
        except (ValueError, TypeError):
            role_int = -1

        # Determine what to show
        show_p201 = show_pother = show_l201 = show_lother = False
        show_c201 = show_cother = False

        if role_int == 626:
            show_pother = True
            show_cother = True
        elif role_int == 612:
            show_p201 = True
            show_lother = True
            show_c201 = True
        elif role_int == 620:
            show_lother = True
        elif role_int == 631:
            show_p201 = True
            show_c201 = True

        # Create masked copy
        return SalesBySalesmanRow(
            period_start=self.period_start,
            period_end=self.period_end,
            emp_id=self.emp_id,
            name=self.name,
            role=self.role,
            custs=self.custs,
            parts_201=self.parts_201 if show_p201 else 0.0,
            parts_other=self.parts_other if show_pother else 0.0,
            labor_201=self.labor_201 if show_l201 else 0.0,
            labor_other=self.labor_other if show_lother else 0.0,
            cost_parts_201=self.cost_parts_201 if show_c201 else 0.0,
            cost_parts_other=self.cost_parts_other if show_cother else 0.0,
            commission=self.commission,
        )


class SalesByCustomerRow(BaseModel):
    """Single row for sales-by-customer report (per employee)."""
    period_start: str
    period_end: str
    emp_id: str
    emp_name: str
    emp_role: str
    bill_cus_id: str
    customer_name: str
    custs: int = 1

    # Revenue buckets
    parts_201: float = 0.0
    parts_other: float = 0.0
    labor_201: float = 0.0
    labor_other: float = 0.0

    # Cost buckets
    cost_parts_201: float = 0.0
    cost_parts_other: float = 0.0


class SalesReportRequest(BaseModel):
    """Request for generating sales reports."""
    model_config = ConfigDict(extra="forbid")

    start_date: datetime = Field(..., description="Report start date")
    end_date: datetime = Field(..., description="Report end date (inclusive)")
    branch_201: str = Field(default="201", description="Special branch ID for bucketing")
    roles: List[int] = Field(default=[612, 620, 626, 631], description="Salesman roles to include")
    posted_only: bool = Field(default=True, description="Only include posted transactions")
    output_format: str = Field(default="csv", description="Output format (csv, json)")

    # File promotion settings
    use_pending: bool = Field(default=True, description="Write to .pending file first")
    auto_promote: bool = Field(default=False, description="Auto-promote .pending to final")


class SalesReportResponse(BaseModel):
    """Response from sales report generation."""
    model_config = ConfigDict(extra="allow")

    report_type: str = Field(..., description="Report type (salesman/customer)")
    period_start: str
    period_end: str
    employee_count: int
    row_count: int
    customer_count: Optional[int] = Field(None, description="Number of unique customers (only for customer report)")
    output_path: Optional[str] = None
    promoted: bool = False
    errors: List[str] = Field(default_factory=list)


class SalesReportJobRequest(BaseModel):
    """Request to schedule/queue a sales report job."""
    model_config = ConfigDict(extra="forbid")

    report_type: str = Field(..., description="salesman or customer")
    request: SalesReportRequest
    schedule: Optional[str] = Field(None, description="Cron expression for scheduling")
