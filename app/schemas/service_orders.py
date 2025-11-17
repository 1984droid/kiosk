# app/schemas/service_orders.py
from datetime import date, datetime
from typing import Optional, List

from pydantic import BaseModel


class ServiceOrderSummary(BaseModel):
    sls_id: Optional[str] = None          # SVSLS.id (ES130000575)

    branch_id: Optional[str] = None       # SVSLS.brn_id ("130")
    branch_name: Optional[str] = None
    sls_type: Optional[str] = None        # SVSLS.sls_typ_id (SRFAB / SRDET / etc.)
    posted: Optional[int] = None          # SVSLS.posted (0=open, !=0 closed)
    estimate: Optional[int] = None
    status_code: Optional[int] = None     # SVSLS.status

    fleet_unit_id: Optional[str] = None   # SVSLS.unt_id
    vin: Optional[str] = None             # SVSLS.vin

    customer_id: Optional[str] = None     # SVSLS.cus_id
    customer_name: Optional[str] = None   # SVSLS.cus_name
    customer_phone: Optional[str] = None  # SVSLS.cus_phone_1

    writer_id: Optional[str] = None       # SVSLS.emp_id_writer
    writer_name: str | None = None

    amount_subtotal: Optional[float] = None  # SVSLS.amt_subtotal
    amount_parts: Optional[float] = None     # SVSLS.amt_parts
    amount_labor: Optional[float] = None     # SVSLS.amt_labor
    amount_supplies: Optional[float] = None  # SVSLS.amt_supplies
    hours_bill: Optional[float] = None       # SVSLS.hrs_bill

    status_label: Optional[str] = None    # friendly version of status

    created_datetime: Optional[datetime] = None   # SVSLS.date_create
    scheduled_datetime: Optional[datetime] = None # SVSLS.date_schedule
    promised_date: Optional[date] = None          # SVSLS.date_promise.date()

# app/schemas/service_orders.py

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel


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

class ServiceOrderOperationWithItems(BaseModel):
    operation: ServiceOrderOperationSummary
    items: List[ServiceOrderItemSummary] = []

class ServiceOrderDetail(BaseModel):
    header: ServiceOrderSummary         # you already have this
    operations: List[ServiceOrderOperationWithItems] = []