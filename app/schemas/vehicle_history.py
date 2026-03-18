# app/schemas/vehicle_history.py
"""
Schema definitions for vehicle service history and cost of ownership endpoints.

This module defines:
- DTOs for mapping raw Excede data (VHVIN, COCUS)
- Structured response models for API responses
- Cost of ownership summary models
"""

from datetime import datetime, date
from typing import Optional, List, Dict
from pydantic import BaseModel

# ============================================================================
# DTOs - Data Transfer Objects (Internal mappings from Excede models)
# ============================================================================


class VehicleDTO(BaseModel):
    """DTO mapping from VHVIN Excede model"""

    # Identity
    id: str  # VHVIN.id
    vin: Optional[str] = None
    unit_id: Optional[str] = None

    # Vehicle specs
    make: Optional[str] = None
    model: Optional[str] = None
    year: Optional[str] = None

    # Condition & usage
    odometer: int = 0  # VHVIN.odom
    engine_hours: Optional[int] = None  # VHVIN.hrs_engine
    condition: Optional[int] = None
    status: Optional[int] = None

    # Ownership
    customer_id: Optional[str] = None  # VHVIN.cus_id
    customer_name: Optional[str] = None  # VHVIN.cus_name
    branch_id: Optional[str] = None  # VHVIN.brn_id

    # Dates
    date_in_service: Optional[datetime] = None


class CustomerDTO(BaseModel):
    """DTO mapping from COCUS Excede model"""

    # Identity
    id: str  # COCUS.id
    name: Optional[str] = None

    # Contact info
    phone_home: Optional[str] = None
    phone_work: Optional[str] = None
    phone_other: Optional[str] = None
    email_home: Optional[str] = None
    email_work: Optional[str] = None
    email_other: Optional[str] = None

    # Address
    addr_1: Optional[str] = None
    addr_2: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    post: Optional[str] = None

    # Account info
    customer_type: Optional[str] = None  # COCUS.typ
    account_balance: float = 0.0  # COCUS.amt_bal_account
    credit_limit: float = 0.0  # COCUS.amt_cr_limit
    inactive: bool = False  # COCUS.inactive != 0


# ============================================================================
# Structured Response Models - For API responses
# ============================================================================


class CustomerInfo(BaseModel):
    """Structured customer information for responses"""

    id: str
    name: Optional[str] = None
    phone: Optional[str] = None  # Best available phone
    email: Optional[str] = None  # Best available email
    city: Optional[str] = None
    state: Optional[str] = None


class VehicleInfo(BaseModel):
    """Structured vehicle information for responses"""

    id: str
    vin: Optional[str] = None
    unit_id: Optional[str] = None

    # Vehicle details
    make: Optional[str] = None
    model: Optional[str] = None
    year: Optional[str] = None

    # Condition
    odometer: int = 0
    engine_hours: Optional[int] = None
    condition_code: Optional[int] = None
    condition_label: Optional[str] = None
    status_code: Optional[int] = None
    status_label: Optional[str] = None

    # Ownership
    customer: CustomerInfo
    branch: Optional[str] = None


class ServiceOrderAmounts(BaseModel):
    """Financial amounts for a service order"""

    subtotal: float = 0.0
    parts: float = 0.0
    labor: float = 0.0
    sublet: float = 0.0
    misc: float = 0.0
    supplies: float = 0.0
    diagnostic: float = 0.0
    tax_1: float = 0.0
    tax_2: float = 0.0


class ServiceOrderHours(BaseModel):
    """Hour metrics for a service order"""

    flat: float = 0.0
    bill: float = 0.0
    actual: float = 0.0


class ServiceItem(BaseModel):
    """A single service item (part or labor)"""

    id: int
    ops_id: Optional[int] = None
    item_type: Optional[int] = None  # SVSLSITM.itm_typ
    item_type_label: Optional[str] = None  # From COLOOKUP
    item_code: Optional[str] = None  # SVSLSITM.sv_itm (part number or labor code)
    description: Optional[str] = None  # SVSLSITM.des

    # Quantities
    qty_shipped: float = 0.0
    qty_backorder: float = 0.0

    # Pricing
    price: float = 0.0
    cost: float = 0.0

    # Labor hours (if this is a labor item)
    hours_flat: Optional[float] = None
    hours_bill: Optional[float] = None
    hours_actual: Optional[float] = None

    # Employee
    employee_id: Optional[str] = None
    employee_name: Optional[str] = None


class ServiceHistoryEntry(BaseModel):
    """A single service history record (summary level)"""

    # Identity
    sls_id: str
    invoice_sls_id: Optional[str] = None

    # Dates
    date_open: Optional[datetime] = None
    date_invoice: Optional[datetime] = None
    date_create: Optional[datetime] = None

    # Vehicle condition at service
    odometer_in: Optional[int] = None
    odometer_out: Optional[int] = None
    engine_hours: Optional[int] = None

    # Service details
    branch_id: Optional[str] = None
    branch_name: Optional[str] = None
    service_type_id: Optional[str] = None
    status_code: Optional[int] = None
    status_label: Optional[str] = None
    posted: bool = False
    estimate: bool = False

    # Counts
    operations_count: int = 0
    items_count: int = 0

    # Financial
    amounts: ServiceOrderAmounts
    hours: ServiceOrderHours

    # Items (parts and labor)
    items: List[ServiceItem] = []

    # Reference
    ref: Optional[str] = None
    customer_po: Optional[str] = None


class DateRange(BaseModel):
    """Date range for summary statistics"""

    from_date: Optional[date] = None
    to_date: Optional[date] = None


class CostOfOwnershipSummary(BaseModel):
    """Aggregated cost of ownership metrics"""

    # Summary counts
    total_services: int = 0
    total_operations: int = 0
    total_items: int = 0

    # Financial totals
    total_cost: float = 0.0
    total_parts: float = 0.0
    total_labor: float = 0.0
    total_sublet: float = 0.0
    total_misc: float = 0.0
    total_supplies: float = 0.0
    total_diagnostic: float = 0.0
    total_tax: float = 0.0

    # Averages
    avg_cost_per_service: float = 0.0
    avg_parts_per_service: float = 0.0
    avg_labor_per_service: float = 0.0

    # Hours
    total_hours: float = 0.0
    avg_hours_per_service: float = 0.0

    # Odometer
    odometer_start: Optional[int] = None
    odometer_end: Optional[int] = None
    odometer_delta: Optional[int] = None
    cost_per_mile: Optional[float] = None  # Only if odometer delta available

    # Date range
    date_range: DateRange

    # Breakdown by branch
    services_by_branch: Dict[str, int] = {}  # branch_id -> count
    cost_by_branch: Dict[str, float] = {}  # branch_id -> total cost


class VehicleServiceHistoryResponse(BaseModel):
    """Complete vehicle service history response"""

    vehicle: VehicleInfo
    service_history: List[ServiceHistoryEntry] = []
    cost_summary: CostOfOwnershipSummary
