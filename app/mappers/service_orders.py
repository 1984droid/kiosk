# app/mappers/service_orders.py
from __future__ import annotations

from datetime import datetime
from typing import Optional
from collections.abc import Callable

from excede_sdk.excede_api_client.types import UNSET, Unset

from excede_sdk.excede_api_client.models.svsls import SVSLS
from excede_sdk.excede_api_client.models.svslsops import SVSLSOPS
from excede_sdk.excede_api_client.models.svslsitm import SVSLSITM

from app.schemas.service_orders import (
    ServiceOrderSummary,
    ServiceOrderOperationSummary,
    ServiceOrderItemSummary,
)

def _norm_str(value: None | str | Unset) -> Optional[str]:
    if isinstance(value, Unset):
        return None
    return value


def _norm_int(value: int | Unset) -> Optional[int]:
    if isinstance(value, Unset):
        return None
    return value


def _norm_float(value: float | Unset) -> Optional[float]:
    if isinstance(value, Unset):
        return None
    return value


def _norm_dt(value: datetime | Unset | None) -> Optional[datetime]:
    if isinstance(value, Unset):
        return None
    return value


def status_label_from_code(code: Optional[int]) -> Optional[str]:
    # TODO: you can refine this once you know what your codes mean
    if code is None:
        return None
    mapping = {
        752: "Open",   # example; adjust to your reality
    }
    return mapping.get(code, f"Status {code}")


def svsls_to_summary(
        row: SVSLS,
        *,
        employee_name_lookup: EmployeeNameLookup | None = None,
        branch_name: Optional[str] | None = None,
) -> ServiceOrderSummary:
    promised_dt = _norm_dt(row.date_promise)
    sched_dt = _norm_dt(row.date_schedule)
    created_dt = _norm_dt(row.date_create)
    status_code = _norm_int(row.status)
    writer_id = _norm_str(row.emp_id_writer)

    return ServiceOrderSummary(
        sls_id=_norm_str(row.id),

        branch_id=_norm_str(row.brn_id),
        branch_name=branch_name,
        sls_type=_norm_str(row.sls_typ_id),
        estimate=_norm_int(row.estimate),
        posted=_norm_int(row.posted),
        status_code=status_code,

        writer_id=_norm_str(row.emp_id_writer),
        writer_name=employee_name_lookup(writer_id) if employee_name_lookup else None,

        fleet_unit_id=_norm_str(row.fleet_unt_id),
        vin=_norm_str(row.vin),

        customer_id=_norm_str(row.cus_id),
        customer_name=_norm_str(row.cus_name),
        customer_phone=_norm_str(row.cus_phone_1),

        amount_subtotal=_norm_float(row.amt_subtotal),
        amount_parts=_norm_float(row.amt_parts),
        amount_labor=_norm_float(row.amt_labor),
        amount_supplies=_norm_float(row.amt_supplies),
        hours_bill=_norm_float(row.hrs_bill),

        status_label=status_label_from_code(status_code),

        created_datetime=created_dt,
        scheduled_datetime=sched_dt,
        promised_date=promised_dt.date() if promised_dt else None,
    )

def svslsops_to_operation_summary(row: SVSLSOPS) -> ServiceOrderOperationSummary:
    created = _norm_dt(row.date_create)
    updated = _norm_dt(row.date_update)
    expire = _norm_dt(row.date_expire)

    status_code = _norm_int(row.status)
    complete_flag = _norm_int(row.complete)

    return ServiceOrderOperationSummary(
        sls_id=_norm_str(row.sls_id),
        ops_id=_norm_int(row.ops_id),
        job_id=_norm_str(row.job_id),

        ro_type=_norm_str(row.sls_typ_id),
        condition=_norm_str(row.condition),
        cause=_norm_str(row.cause),
        correction=_norm_str(row.correction),

        warranty_claim_number=_norm_str(row.clm_nbr),
        warranty_claim_amount=_norm_float(row.amt_clm),

        tech_id=_norm_str(row.emp_id),
        writer_id=_norm_str(row.emp_id_spn),

        status_code=status_code,
        status_label=status_label_from_code(status_code),
        is_complete=(complete_flag != 0) if complete_flag is not None else None,

        amount_parts=_norm_float(row.amt_parts),
        amount_labor=_norm_float(row.amt_labor),
        amount_sublet=_norm_float(row.amt_sublet),
        amount_misc=_norm_float(row.amt_misc),
        amount_tax=_norm_float(row.amt_tax),
        amount_subtotal=_norm_float(row.amt_subtotal),

        created_at=created,
        updated_at=updated,
        expire_at=expire,
    )

def svslsitm_to_item_summary(row: SVSLSITM) -> ServiceOrderItemSummary:
    created = _norm_dt(row.date_create)
    updated = _norm_dt(row.date_update)

    complete_flag = _norm_int(row.complete)
    use_flat_flag = _norm_int(row.use_hrs_flat)

    return ServiceOrderItemSummary(
        id=_norm_int(row.id),
        sls_id=_norm_str(row.sls_id),
        ops_id=_norm_int(row.ops_id),

        item_type=_norm_int(row.itm_typ),
        item_code=_norm_str(row.sv_itm),
        description=_norm_str(row.des),
        class_id=_norm_str(row.cla_id),
        reason=_norm_str(row.reason),

        qty_ship=_norm_float(row.qty_ship),
        qty_backorder=_norm_float(row.qty_backorder),

        hours_flat=_norm_float(row.hrs_flat),
        hours_bill=_norm_float(row.hrs_bill),
        hours_cost=_norm_float(row.hrs_cost),
        hours_actual=_norm_float(row.hrs_actual),
        mins_per_segment=_norm_int(row.mins_per_segment),
        use_flat_hours=(use_flat_flag != 0) if use_flat_flag is not None else None,

        amount_price=_norm_float(row.amt_price),
        amount_price_suggest=_norm_float(row.amt_price_suggest),
        amount_cost=_norm_float(row.amt_cost),
        amount_rebate=_norm_float(row.amt_rebate),

        is_complete=(complete_flag != 0) if complete_flag is not None else None,
        labor_tech_id=_norm_str(row.emp_id_lbr),
        tax_id=_norm_str(row.tax_id),
        emp_id=_norm_str(row.emp_id),
        emp_id_spn=_norm_str(row.emp_id_spn),

        created_at=created,
        updated_at=updated,
    )
