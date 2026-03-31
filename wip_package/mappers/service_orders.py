from __future__ import annotations

from datetime import datetime
from typing import Optional
from collections.abc import Callable

from excede_sdk.excede_api_client.types import UNSET, Unset
from excede_sdk.excede_api_client.models.svsls import SVSLS as ExcedeSVSLS
from excede_sdk.excede_api_client.models.svslsops import SVSLSOPS as ExcedeSVSLSOPS
from excede_sdk.excede_api_client.models.svslsitm import SVSLSITM as ExcedeSVSLSITM

from app.schemas.service_orders import (
    # Header
    ServiceOrderHeaderDTO,
    ServiceOrderSummary,
    ServiceOrderBranch,
    ServiceOrderStatus,
    ServiceOrderCustomer,
    ServiceOrderVehicle,
    ServiceOrderStaff,
    ServiceOrderAmounts,
    ServiceOrderHours,
    ServiceOrderDates,
    # Operations
    ServiceOrderOperationDTO,
    ServiceOrderOperationSummary,
    ServiceOrderOperationStatus,
    ServiceOrderOperationStaff,
    ServiceOrderOperationAmounts,
    ServiceOrderOperationDates,
    # Items
    ServiceOrderItemDTO,
    ServiceOrderItemSummary,
    ServiceOrderItemHours,
    ServiceOrderItemQty,
    ServiceOrderItemStaff,
    ServiceOrderItemDates,
)

EmployeeNameLookup = Callable[[str | None], str | None]
StatusLabelLookup = Callable[[int], str]


# ---------------------------------------------------------------------------
# Normalization helpers
# ---------------------------------------------------------------------------

def _is_unset(value: object) -> bool:
    return isinstance(value, Unset) or value is UNSET


def _norm_str(value: None | str | Unset) -> Optional[str]:
    if _is_unset(value) or value is None:
        return None
    return value


def _norm_int(value: int | None | Unset) -> Optional[int]:
    if _is_unset(value) or value is None:
        return None
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _norm_float(value: float | int | None | Unset) -> float:
    if _is_unset(value) or value is None:
        return 0.0
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def _norm_dt(value: datetime | None | Unset) -> Optional[datetime]:
    if _is_unset(value):
        return None
    return value


# ---------------------------------------------------------------------------
# Status labels
# ---------------------------------------------------------------------------

def status_label_from_code(code: Optional[int]) -> Optional[str]:
    if code is None:
        return None
    mapping = {
        752: "Open",   # adjust mapping as you refine codes
    }
    return mapping.get(code, f"Status {code}")


# ---------------------------------------------------------------------------
# Header: Excede SVSLS -> DTO
# ---------------------------------------------------------------------------

def excede_svsls_to_header_dto(row: ExcedeSVSLS) -> ServiceOrderHeaderDTO:
    return ServiceOrderHeaderDTO(
        sls_id=_norm_str(row.id) or "",
        invoice_sls_id=_norm_str(getattr(row, "invoice_sls_id", None)),

        status=_norm_int(row.status),
        posted=bool(_norm_int(row.posted) or 0),
        estimate=bool(_norm_int(row.estimate) or 0),
        ref=_norm_str(getattr(row, "ref", None)),

        branch_id=_norm_str(row.brn_id),
        sls_type_id=_norm_str(row.sls_typ_id),

        unit_id=_norm_str(row.unt_id),
        vin=_norm_str(row.vin),
        fleet_unit_id=_norm_str(getattr(row, "fleet_unt_id", None)),

        customer_id=_norm_str(row.cus_id),
        customer_name=_norm_str(row.cus_name),
        customer_phone=_norm_str(row.cus_phone_1),
        customer_email=_norm_str(getattr(row, "email", None)),

        bill_customer_id=_norm_str(getattr(row, "bill_cus_id", None)),
        bill_customer_name=_norm_str(getattr(row, "bill_cus_name", None)),

        emp_id=_norm_str(getattr(row, "emp_id", None)),
        emp_id_writer=_norm_str(getattr(row, "emp_id_writer", None)),
        emp_id_rev=_norm_str(getattr(row, "emp_id_rev", None)),

        amount_subtotal=_norm_float(getattr(row, "amt_subtotal", None)),
        amount_parts=_norm_float(getattr(row, "amt_parts", None)),
        amount_labor=_norm_float(getattr(row, "amt_labor", None)),
        amount_sublet=_norm_float(getattr(row, "amt_sublet", None)),
        amount_misc=_norm_float(getattr(row, "amt_misc", None)),
        amount_supplies=_norm_float(getattr(row, "amt_supplies", None)),
        amount_diagnostic=_norm_float(getattr(row, "amt_diagnostic", None)),
        amount_tax_1=_norm_float(getattr(row, "amt_tax_1", None)),
        amount_tax_2=_norm_float(getattr(row, "amt_tax_2", None)),

        hours_flat=_norm_float(getattr(row, "hrs_flat", None)),
        hours_bill=_norm_float(getattr(row, "hrs_bill", None)),
        hours_actual=_norm_float(getattr(row, "hrs_actual", None)),

        date_open=_norm_dt(getattr(row, "date_open", None)),
        date_create=_norm_dt(getattr(row, "date_create", None)),
        date_update=_norm_dt(getattr(row, "date_update", None)),
        date_schedule=_norm_dt(getattr(row, "date_schedule", None)),
        date_promise=_norm_dt(getattr(row, "date_promise", None)),
        date_due=_norm_dt(getattr(row, "date_due", None)),
        date_disc=_norm_dt(getattr(row, "date_disc", None)),
        date_invoice=_norm_dt(getattr(row, "date_invoice", None)),
    )


# ---------------------------------------------------------------------------
# Header DTO -> structured ServiceOrderSummary
# ---------------------------------------------------------------------------

def header_to_summary(
    header: ServiceOrderHeaderDTO,
    *,
    branch_name: str | None = None,
    writer_name: str | None = None,
    status_label_lookup: StatusLabelLookup | None = None,
) -> ServiceOrderSummary:
    status_code = header.status or 0

    if status_label_lookup is not None:
        status_label = status_label_lookup(status_code)
    else:
        status_label = status_label_from_code(status_code) or f"Status {status_code}"

    promised_date = header.date_promise.date() if header.date_promise else None
    due_date = header.date_due.date() if header.date_due else None

    return ServiceOrderSummary(
        sls_id=header.sls_id,
        invoice_sls_id=header.invoice_sls_id,

        branch=ServiceOrderBranch(
            id=header.branch_id or "",
            name=branch_name,
        ),
        type=header.sls_type_id,

        posted=header.posted,
        estimate=header.estimate,

        status=ServiceOrderStatus(
            code=status_code,
            label=status_label,
        ),
        ref=header.ref,

        customer=ServiceOrderCustomer(
            id=header.customer_id,
            name=header.customer_name,
            phone=header.customer_phone,
            email=header.customer_email,
        ),
        vehicle=ServiceOrderVehicle(
            unit_id=header.unit_id,
            fleet_unit_id=header.fleet_unit_id,
            vin=header.vin,
        ),
        staff=ServiceOrderStaff(
            writer_id=header.emp_id_writer,
            writer_name=writer_name,
        ),
        amounts=ServiceOrderAmounts(
            subtotal=header.amount_subtotal,
            parts=header.amount_parts,
            labor=header.amount_labor,
            sublet=header.amount_sublet,
            misc=header.amount_misc,
            supplies=header.amount_supplies,
            diagnostic=header.amount_diagnostic,
            tax_1=header.amount_tax_1,
            tax_2=header.amount_tax_2,
        ),
        hours=ServiceOrderHours(
            flat=header.hours_flat,
            bill=header.hours_bill,
            actual=header.hours_actual,
        ),
        dates=ServiceOrderDates(
            created=header.date_create,
            open=header.date_open,
            scheduled=header.date_schedule,
            promised=promised_date,
            due=due_date,
            invoice=header.date_invoice,
        ),
    )


# ---------------------------------------------------------------------------
# Operations: Excede SVSLSOPS -> DTO -> Summary
# ---------------------------------------------------------------------------

def excede_svslsops_to_operation_dto(row: ExcedeSVSLSOPS) -> ServiceOrderOperationDTO:
    return ServiceOrderOperationDTO(
        sls_id=_norm_str(row.sls_id) or "",
        ops_id=_norm_int(row.ops_id) or 0,
        sls_type_id=_norm_str(row.sls_typ_id),
        status=_norm_int(row.status),
        complete=bool(_norm_int(row.complete) or 0),

        job_id=_norm_str(row.job_id),
        note_id=_norm_int(row.not_id),
        condition=_norm_str(row.condition),
        cause=_norm_str(row.cause),
        correction=_norm_str(row.correction),

        emp_id=_norm_str(row.emp_id),
        emp_id_spn=_norm_str(row.emp_id_spn),

        amount_parts=_norm_float(row.amt_parts),
        amount_labor=_norm_float(row.amt_labor),
        amount_sublet=_norm_float(row.amt_sublet),
        amount_misc=_norm_float(row.amt_misc),
        amount_tax=_norm_float(row.amt_tax),

        amount_cost_parts=_norm_float(row.amt_cost_parts),
        amount_cost_labor=_norm_float(row.amt_cost_labor),
        amount_cost_sublet=_norm_float(row.amt_cost_sublet),
        amount_cost_misc=_norm_float(row.amt_cost_misc),

        date_create=_norm_dt(row.date_create),
        date_update=_norm_dt(row.date_update),
    )


def operation_dto_to_summary(
    op: ServiceOrderOperationDTO,
    *,
    employee_name_lookup: EmployeeNameLookup,
    status_label_lookup: StatusLabelLookup,
) -> ServiceOrderOperationSummary:
    status_code = op.status or 0
    status_label = status_label_lookup(status_code)

    tech_name = employee_name_lookup(op.emp_id)
    advisor_name = employee_name_lookup(op.emp_id_spn)

    return ServiceOrderOperationSummary(
        sls_id=op.sls_id,
        ops_id=op.ops_id,
        type=op.sls_type_id,
        status=ServiceOrderOperationStatus(
            code=status_code,
            label=status_label,
            complete=op.complete,
        ),
        job_id=op.job_id,
        note_id=op.note_id,
        condition=op.condition,
        cause=op.cause,
        correction=op.correction,
        staff=ServiceOrderOperationStaff(
            emp_update=op.emp_id,
            tech_name=tech_name,
            advisor_id=op.emp_id_spn,
            advisor_name=advisor_name,
        ),
        amounts=ServiceOrderOperationAmounts(
            parts=op.amount_parts,
            labor=op.amount_labor,
            sublet=op.amount_sublet,
            misc=op.amount_misc,
            tax=op.amount_tax,
            cost_parts=op.amount_cost_parts,
            cost_labor=op.amount_cost_labor,
            cost_sublet=op.amount_cost_sublet,
            cost_misc=op.amount_cost_misc,
        ),
        dates=ServiceOrderOperationDates(
            created=op.date_create,
            updated=op.date_update,
        ),
    )


# ---------------------------------------------------------------------------
# Items: Excede SVSLSITM -> DTO -> Summary
# ---------------------------------------------------------------------------

def excede_svslsitm_to_item_dto(row: ExcedeSVSLSITM) -> ServiceOrderItemDTO:
    return ServiceOrderItemDTO(
        id=_norm_int(row.id) or 0,
        complete=bool(_norm_int(row.complete) or 0),

        sls_id=_norm_str(row.sls_id) or "",
        ops_id=_norm_int(row.ops_id) or 0,

        item_type=_norm_int(row.itm_typ),
        code=_norm_str(row.sv_itm),
        description=_norm_str(row.des),
        reason=_norm_str(row.reason),

        amount_price=_norm_float(row.amt_price),
        amount_cost=_norm_float(row.amt_cost),
        hours_cost=_norm_float(row.hrs_cost),

        qty_ship=_norm_float(row.qty_ship),
        qty_backorder=_norm_float(row.qty_backorder),
        hours_flat=_norm_float(row.hrs_flat),
        hours_bill=_norm_float(row.hrs_bill),
        hours_actual=_norm_float(row.hrs_actual),

        emp_id=_norm_str(row.emp_id),
        emp_id_lbr=_norm_str(row.emp_id_lbr),
        emp_id_spn=_norm_str(row.emp_id_spn),

        date_create=_norm_dt(row.date_create),
        date_update=_norm_dt(row.date_update),
    )


def item_dto_to_summary(
    item: ServiceOrderItemDTO,
    *,
    employee_name_lookup: EmployeeNameLookup,
) -> ServiceOrderItemSummary:
    emp_name = employee_name_lookup(item.emp_id)
    labor_name = employee_name_lookup(item.emp_id_lbr)
    advisor_name = employee_name_lookup(item.emp_id_spn)

    return ServiceOrderItemSummary(
        id=item.id,
        complete=item.complete,
        sls_id=item.sls_id,
        ops_id=item.ops_id,
        item_type=item.item_type,
        code=item.code,
        description=item.description,
        reason=item.reason,
        amount_price=item.amount_price,
        amount_cost=item.amount_cost,
        hours=ServiceOrderItemHours(
            flat=item.hours_flat,
            bill=item.hours_bill,
            actual=item.hours_actual,
        ),
        qty=ServiceOrderItemQty(
            ship=item.qty_ship,
            backorder=item.qty_backorder,
        ),
        staff=ServiceOrderItemStaff(
            emp_id=item.emp_id,
            emp_id_labor=item.emp_id_lbr,
            emp_id_spn=item.emp_id_spn,
            emp_name=emp_name,
            labor_name=labor_name,
            advisor_name=advisor_name,
        ),
        dates=ServiceOrderItemDates(
            created=item.date_create,
            updated=item.date_update,
        ),
    )
