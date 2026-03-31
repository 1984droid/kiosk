"""Service Order models."""

from datetime import datetime
from typing import Optional
from sqlalchemy import String, DateTime, Numeric, Boolean, Integer, ForeignKey, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Branch(Base):
    """Branch/Location model."""

    __tablename__ = "branches"

    id: Mapped[str] = mapped_column(String(10), primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(String(200))
    active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Goals (denormalized for fast access)
    weekly_labor_break_even: Mapped[Optional[float]] = mapped_column(Numeric(10, 2))
    weekly_labor_goal: Mapped[Optional[float]] = mapped_column(Numeric(10, 2))
    weekly_total_break_even: Mapped[Optional[float]] = mapped_column(Numeric(10, 2))
    weekly_total_goal: Mapped[Optional[float]] = mapped_column(Numeric(10, 2))

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )


class Employee(Base):
    """Employee model."""

    __tablename__ = "employees"

    id: Mapped[str] = mapped_column(String(20), primary_key=True)
    brn_id: Mapped[str] = mapped_column(String(10), ForeignKey("branches.id"))
    first_name: Mapped[Optional[str]] = mapped_column(String(50))
    last_name: Mapped[Optional[str]] = mapped_column(String(50))
    full_name: Mapped[Optional[str]] = mapped_column(String(100))
    title: Mapped[Optional[str]] = mapped_column(String(50))
    active: Mapped[bool] = mapped_column(Boolean, default=True)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    __table_args__ = (
        Index("idx_emp_branch", "brn_id"),
        Index("idx_emp_active", "active"),
    )


class ServiceOrder(Base):
    """Service Order model."""

    __tablename__ = "service_orders"

    # Primary key
    id: Mapped[str] = mapped_column(String(50), primary_key=True)

    # Dimensions
    brn_id: Mapped[str] = mapped_column(String(10), ForeignKey("branches.id"))
    sls_typ_id: Mapped[Optional[str]] = mapped_column(String(20))
    emp_id: Mapped[Optional[str]] = mapped_column(String(20), ForeignKey("employees.id"))
    cus_id: Mapped[Optional[str]] = mapped_column(String(50))
    vin_id: Mapped[Optional[str]] = mapped_column(String(50))

    # Dates
    date_created: Mapped[Optional[datetime]] = mapped_column(DateTime)
    date_promised: Mapped[Optional[datetime]] = mapped_column(DateTime)
    date_invoice: Mapped[Optional[datetime]] = mapped_column(DateTime)
    date_closed: Mapped[Optional[datetime]] = mapped_column(DateTime)

    # Status
    status_code: Mapped[Optional[str]] = mapped_column(String(20))
    estimate: Mapped[bool] = mapped_column(Boolean, default=False)

    # Revenue (amounts)
    amt_labor: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    amt_parts: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    amt_sublet: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    amt_misc: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    amt_supplies: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    amt_diagnostic: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    amt_subtotal: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    amt_tax: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    amt_total: Mapped[float] = mapped_column(Numeric(10, 2), default=0)

    # Costs
    amt_cost_parts: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    amt_cost_sublet: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    amt_cost_misc: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    amt_cost_total: Mapped[float] = mapped_column(Numeric(10, 2), default=0)

    # Metadata
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )
    synced_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    __table_args__ = (
        Index("idx_so_branch_invoice", "brn_id", "date_invoice"),
        Index("idx_so_date_invoice", "date_invoice"),
        Index("idx_so_branch_created", "brn_id", "date_created"),
        Index("idx_so_status", "status_code"),
        Index("idx_so_synced", "synced_at"),
    )
