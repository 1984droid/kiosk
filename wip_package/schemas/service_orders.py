# app/schemas/service_orders.py
from pydantic import BaseModel
from datetime import date, datetime
from typing import Optional, List

from datetime import datetime, date
from typing import Optional
from pydantic import BaseModel

#====HEADER

class ServiceOrderHeaderDTO(BaseModel):
    # Ids & status
    sls_id: str
    invoice_sls_id: Optional[str] = None
    status: Optional[int] = None
    posted: bool = False
    estimate: bool = False
    ref: Optional[str] = None

    # Branch & type
    branch_id: Optional[str] = None
    sls_type_id: Optional[str] = None

    # Unit / vehicle
    unit_id: Optional[str] = None
    vin: Optional[str] = None
    fleet_unit_id: Optional[str] = None

    # Customer
    customer_id: Optional[str] = None
    customer_name: Optional[str] = None
    customer_phone: Optional[str] = None
    customer_email: Optional[str] = None

    # Bill-to
    bill_customer_id: Optional[str] = None
    bill_customer_name: Optional[str] = None

    # Employees
    emp_id: Optional[str] = None
    emp_id_writer: Optional[str] = None
    emp_id_rev: Optional[str] = None

    # Amounts (basic for now)
    amount_subtotal: float = 0
    amount_parts: float = 0
    amount_labor: float = 0
    amount_sublet: float = 0
    amount_misc: float = 0
    amount_supplies: float = 0
    amount_diagnostic: float = 0
    amount_tax_1: float = 0
    amount_tax_2: float = 0

    # Hours
    hours_flat: float = 0
    hours_bill: float = 0
    hours_actual: float = 0

    # Dates
    date_open: Optional[datetime] = None
    date_create: Optional[datetime] = None
    date_update: Optional[datetime] = None
    date_schedule: Optional[datetime] = None
    date_promise: Optional[datetime] = None
    date_due: Optional[datetime] = None
    date_disc: Optional[datetime] = None
    date_invoice: Optional[datetime] = None

class ServiceOrderBranch(BaseModel):
    id: str
    name: Optional[str] = None

class ServiceOrderStatus(BaseModel):
    code: int
    label: str

class ServiceOrderCustomer(BaseModel):
    id: Optional[str] = None
    name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None

class ServiceOrderVehicle(BaseModel):
    unit_id: Optional[str] = None
    fleet_unit_id: Optional[str] = None
    vin: Optional[str] = None

class ServiceOrderStaff(BaseModel):
    writer_id: Optional[str] = None
    writer_name: Optional[str] = None
    # later: tech_id, tech_name, advisor_id, advisor_name, etc.

class ServiceOrderAmounts(BaseModel):
    subtotal: float = 0
    parts: float = 0
    labor: float = 0
    sublet: float = 0
    misc: float = 0
    supplies: float = 0
    diagnostic: float = 0
    tax_1: float = 0
    tax_2: float = 0

class ServiceOrderHours(BaseModel):
    flat: float = 0
    bill: float = 0
    actual: float = 0

class ServiceOrderDates(BaseModel):
    created: Optional[datetime] = None
    open: Optional[datetime] = None
    scheduled: Optional[datetime] = None
    promised: Optional[date] = None
    due: Optional[date] = None
    invoice: Optional[datetime] = None

class ServiceOrderSummary(BaseModel):
    sls_id: str
    invoice_sls_id: Optional[str] = None

    branch: ServiceOrderBranch
    type: Optional[str] = None

    posted: bool = False
    estimate: bool = False

    status: ServiceOrderStatus
    ref: Optional[str] = None

    customer: ServiceOrderCustomer
    vehicle: ServiceOrderVehicle
    staff: ServiceOrderStaff
    amounts: ServiceOrderAmounts
    hours: ServiceOrderHours
    dates: ServiceOrderDates

#====OPERATIONS

class ServiceOrderOperationSummary(BaseModel):
    # Keys / linkage
    sls_id: Optional[str] = None          # SVSLSOPS.sls_id
    ops_id: Optional[int] = None          # SVSLSOPS.ops_id
    job_id: Optional[str] = None          # SVSLSOPS.job_id

    # Type / description
    ro_type: Optional[str] = None         # SVSLSOPS.sls_typ_id
    condition: Optional[str] = None       # SVSLSOPS.condition
    cause: Optional[str] = None           # SVSLSOPS.cause
    correction: Optional[str] = None      # SVSLSOPS.correction

    # Warranty / claim
    warranty_claim_number: Optional[str] = None  # SVSLSOPS.clm_nbr
    warranty_claim_amount: Optional[float] = None  # SVSLSOPS.amt_clm

    # People
    tech_id: Optional[str] = None         # SVSLSOPS.emp_id
    writer_id: Optional[str] = None       # SVSLSOPS.emp_id_spn

    # Status
    status_code: Optional[int] = None     # SVSLSOPS.status
    status_label: Optional[str] = None
    is_complete: Optional[bool] = None    # SVSLSOPS.complete != 0

    # Money
    amount_parts: Optional[float] = None      # SVSLSOPS.amt_parts
    amount_labor: Optional[float] = None      # SVSLSOPS.amt_labor
    amount_sublet: Optional[float] = None     # SVSLSOPS.amt_sublet
    amount_misc: Optional[float] = None       # SVSLSOPS.amt_misc
    amount_tax: Optional[float] = None        # SVSLSOPS.amt_tax
    amount_subtotal: Optional[float] = None   # SVSLSOPS.amt_subtotal

    # Timestamps
    created_at: Optional[datetime] = None     # SVSLSOPS.date_create
    updated_at: Optional[datetime] = None     # SVSLSOPS.date_update
    expire_at: Optional[datetime] = None      # SVSLSOPS.date_expire

class ServiceOrderOperationDTO(BaseModel):
    # Identity / status
    sls_id: str                 # SVSLSOPS.sls_id
    ops_id: int                 # SVSLSOPS.ops_id
    sls_type_id: Optional[str] = None
    status: Optional[int] = None
    complete: bool = False      # SVSLSOPS.complete (0/1 -> bool)

    # Job info
    job_id: Optional[str] = None
    note_id: Optional[int] = None
    condition: Optional[str] = None
    cause: Optional[str] = None
    correction: Optional[str] = None

    # Staff
    emp_id: Optional[str] = None       # primary tech
    emp_id_spn: Optional[str] = None   # service advisor

    # Amounts (sell)
    amount_parts: float = 0.0
    amount_labor: float = 0.0
    amount_sublet: float = 0.0
    amount_misc: float = 0.0
    amount_tax: float = 0.0

    # Amounts (cost)
    amount_cost_parts: float = 0.0
    amount_cost_labor: float = 0.0
    amount_cost_sublet: float = 0.0
    amount_cost_misc: float = 0.0

    # Dates
    date_create: Optional[datetime] = None
    date_update: Optional[datetime] = None

class ServiceOrderItemSummary(BaseModel):
    # Keys / linkage
    id: Optional[int] = None              # SVSLSITM.id
    sls_id: Optional[str] = None          # SVSLSITM.sls_id
    ops_id: Optional[int] = None          # SVSLSITM.ops_id

    # What is this line?
    item_type: Optional[int] = None       # SVSLSITM.itm_typ (code: labor/part/misc)
    item_code: Optional[str] = None       # SVSLSITM.sv_itm
    description: Optional[str] = None     # SVSLSITM.des
    class_id: Optional[str] = None        # SVSLSITM.cla_id
    reason: Optional[str] = None          # SVSLSITM.reason

    # Quantities
    qty_ship: Optional[float] = None      # SVSLSITM.qty_ship
    qty_backorder: Optional[float] = None # SVSLSITM.qty_backorder

    # Hours (mostly for labor lines)
    hours_flat: Optional[float] = None    # SVSLSITM.hrs_flat
    hours_bill: Optional[float] = None    # SVSLSITM.hrs_bill
    hours_cost: Optional[float] = None    # SVSLSITM.hrs_cost
    hours_actual: Optional[float] = None  # SVSLSITM.hrs_actual
    mins_per_segment: Optional[int] = None    # SVSLSITM.mins_per_segment
    use_flat_hours: Optional[bool] = None     # SVSLSITM.use_hrs_flat != 0

    # Money
    amount_price: Optional[float] = None      # SVSLSITM.amt_price
    amount_price_suggest: Optional[float] = None  # SVSLSITM.amt_price_suggest
    amount_cost: Optional[float] = None       # SVSLSITM.amt_cost
    amount_rebate: Optional[float] = None     # SVSLSITM.amt_rebate

    # Status / ownership
    is_complete: Optional[bool] = None        # SVSLSITM.complete != 0
    labor_tech_id: Optional[str] = None       # SVSLSITM.emp_id_lbr
    tax_id: Optional[str] = None              # SVSLSITM.tax_id
    emp_id: Optional[str] = None              # SVSLSITM.emp_id
    emp_id_spn: Optional[str] = None          # SVSLSITM.emp_id_spn

    # Timestamps
    created_at: Optional[datetime] = None     # SVSLSITM.date_create
    updated_at: Optional[datetime] = None     # SVSLSITM.date_update

class ServiceOrderItemDTO(BaseModel):
    # Identity / status
    id: int                      # SVSLSITM.id (line id)
    complete: bool = False       # SVSLSITM.complete (0/1 -> bool)

    sls_id: str                  # SVSLSITM.sls_id
    ops_id: int                  # SVSLSITM.ops_id

    # Item info
    item_type: Optional[int] = None     # itm_typ (labor/part/misc/etc)
    code: Optional[str] = None          # sv_itm
    description: Optional[str] = None   # des
    reason: Optional[str] = None        # reason

    # Money / hours / qty
    amount_price: float = 0.0
    amount_cost: float = 0.0
    hours_cost: float = 0.0

    qty_ship: float = 0.0
    qty_backorder: float = 0.0
    hours_flat: float = 0.0
    hours_bill: float = 0.0
    hours_actual: float = 0.0

    # Staff on the line
    emp_id: Optional[str] = None
    emp_id_lbr: Optional[str] = None
    emp_id_spn: Optional[str] = None

    # Dates
    date_create: Optional[datetime] = None
    date_update: Optional[datetime] = None

class ServiceOrderOperationWithItems(BaseModel):
    operation: ServiceOrderOperationSummary
    items: List[ServiceOrderItemSummary] = []

class ServiceOrderDetail(BaseModel):
    header: ServiceOrderSummary         # you already have this
    operations: List[ServiceOrderOperationWithItems] = []

class ServiceOrderOperationStatus(BaseModel):
    code: int
    label: str
    complete: bool

class ServiceOrderOperationStaff(BaseModel):
    tech_id: Optional[str] = None
    tech_name: Optional[str] = None
    advisor_id: Optional[str] = None
    advisor_name: Optional[str] = None

class ServiceOrderOperationAmounts(BaseModel):
    parts: float = 0.0
    labor: float = 0.0
    sublet: float = 0.0
    misc: float = 0.0
    tax: float = 0.0

    cost_parts: float = 0.0
    cost_labor: float = 0.0
    cost_sublet: float = 0.0
    cost_misc: float = 0.0

class ServiceOrderOperationDates(BaseModel):
    created: Optional[datetime] = None
    updated: Optional[datetime] = None

#====ITEMS

class ServiceOrderItemHours(BaseModel):
    flat: float = 0.0
    bill: float = 0.0
    actual: float = 0.0

class ServiceOrderItemQty(BaseModel):
    ship: float = 0.0
    backorder: float = 0.0

class ServiceOrderItemStaff(BaseModel):
    emp_id: Optional[str] = None
    emp_id_labor: Optional[str] = None
    emp_id_spn: Optional[str] = None
    emp_name: Optional[str] = None
    labor_name: Optional[str] = None
    advisor_name: Optional[str] = None

class ServiceOrderItemDates(BaseModel):
    created: Optional[datetime] = None
    updated: Optional[datetime] = None