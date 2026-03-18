# app/mappers/vehicle_history.py
"""
Mapping functions for vehicle service history.

Transforms raw Excede models (VHVIN, COCUS, SVSLS) into application DTOs and response models.
"""

from __future__ import annotations

from datetime import datetime, date
from typing import Optional, List
from collections.abc import Callable

from excede_sdk.excede_api_client.types import UNSET, Unset
from excede_sdk.excede_api_client.models.vhvin import VHVIN as ExcedeVHVIN
from excede_sdk.excede_api_client.models.cocus import COCUS as ExcedeCOCUS
from excede_sdk.excede_api_client.models.svsls import SVSLS as ExcedeSVSLS
from excede_sdk.excede_api_client.models.svslsitm import SVSLSITM as ExcedeSVSLSITM

from app.schemas.vehicle_history import (
    VehicleDTO,
    CustomerDTO,
    VehicleInfo,
    CustomerInfo,
    ServiceHistoryEntry,
    ServiceItem,
    ServiceOrderAmounts,
    ServiceOrderHours,
    CostOfOwnershipSummary,
    DateRange,
)

# Type aliases for lookup functions
StatusLabelLookup = Callable[[int], str]


# ---------------------------------------------------------------------------
# Normalization helpers (from service_orders mappers)
# ---------------------------------------------------------------------------


def _is_unset(value: object) -> bool:
    """Check if value is UNSET or Unset type"""
    return isinstance(value, Unset) or value is UNSET


def _norm_str(value: None | str | Unset) -> Optional[str]:
    """Normalize string value from Excede"""
    if _is_unset(value) or value is None:
        return None
    return value


def _norm_int(value: int | None | Unset) -> Optional[int]:
    """Normalize int value from Excede"""
    if _is_unset(value) or value is None:
        return None
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _norm_float(value: float | int | None | Unset) -> float:
    """Normalize float value from Excede"""
    if _is_unset(value) or value is None:
        return 0.0
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def _norm_dt(value: datetime | None | Unset) -> Optional[datetime]:
    """Normalize datetime value from Excede"""
    if _is_unset(value):
        return None
    return value


def _norm_bool(value: int | None | Unset) -> bool:
    """Normalize boolean from int (Excede convention: 0 = False, non-zero = True)"""
    if _is_unset(value) or value is None:
        return False
    return bool(value)


# ---------------------------------------------------------------------------
# Vehicle mappings: Excede VHVIN -> VehicleDTO -> VehicleInfo
# ---------------------------------------------------------------------------


def excede_vhvin_to_vehicle_dto(row: ExcedeVHVIN) -> VehicleDTO:
    """
    Map Excede VHVIN model to VehicleDTO.

    Args:
        row: VHVIN record from Excede

    Returns:
        VehicleDTO with normalized fields
    """
    return VehicleDTO(
        # Identity
        id=_norm_str(row.id) or "",
        vin=_norm_str(row.vin),
        unit_id=_norm_str(row.fleet_unt_id),
        # Vehicle specs
        make=_norm_str(row.make),
        model=_norm_str(row.model),
        year=_norm_str(row.model_year),
        # Condition & usage
        odometer=_norm_int(row.odom) or 0,
        engine_hours=_norm_int(row.hrs_engine),
        condition=_norm_int(row.condition),
        status=_norm_int(row.status),
        # Ownership
        customer_id=_norm_str(row.cus_id),
        customer_name=_norm_str(row.cus_name),
        branch_id=_norm_str(row.brn_id),
        # Dates
        date_in_service=_norm_dt(row.date_in_service),
    )


def vehicle_dto_to_info(
    vehicle: VehicleDTO,
    customer: CustomerInfo,
    branch_name: Optional[str] = None,
    condition_label: Optional[str] = None,
    status_label: Optional[str] = None,
) -> VehicleInfo:
    """
    Convert VehicleDTO to structured VehicleInfo for API response.

    Args:
        vehicle: VehicleDTO with normalized data
        customer: CustomerInfo for the vehicle owner
        branch_name: Optional branch name
        condition_label: Optional condition label from COLOOKUP
        status_label: Optional status label from COLOOKUP

    Returns:
        VehicleInfo for API response
    """
    return VehicleInfo(
        id=vehicle.id,
        vin=vehicle.vin,
        unit_id=vehicle.unit_id,
        make=vehicle.make,
        model=vehicle.model,
        year=vehicle.year,
        odometer=vehicle.odometer,
        engine_hours=vehicle.engine_hours,
        condition_code=vehicle.condition,
        condition_label=condition_label,
        status_code=vehicle.status,
        status_label=status_label,
        customer=customer,
        branch=branch_name,
    )


# ---------------------------------------------------------------------------
# Customer mappings: Excede COCUS -> CustomerDTO -> CustomerInfo
# ---------------------------------------------------------------------------


def excede_cocus_to_customer_dto(row: ExcedeCOCUS) -> CustomerDTO:
    """
    Map Excede COCUS model to CustomerDTO.

    Args:
        row: COCUS record from Excede

    Returns:
        CustomerDTO with normalized fields
    """
    return CustomerDTO(
        # Identity
        id=_norm_str(row.id) or "",
        name=_norm_str(row.name),
        # Contact info
        phone_home=_norm_str(row.phone_home),
        phone_work=_norm_str(row.phone_work),
        phone_other=_norm_str(row.phone_other),
        email_home=_norm_str(row.email_home),
        email_work=_norm_str(row.email_work),
        email_other=_norm_str(row.email_other),
        # Address
        addr_1=_norm_str(row.addr_1),
        addr_2=_norm_str(row.addr_2),
        city=_norm_str(row.city),
        state=_norm_str(row.state),
        post=_norm_str(row.post),
        # Account info
        customer_type=_norm_str(row.typ),
        account_balance=_norm_float(row.amt_bal_account),
        credit_limit=_norm_float(row.amt_cr_limit),
        inactive=_norm_bool(row.inactive),
    )


def customer_dto_to_info(customer: CustomerDTO) -> CustomerInfo:
    """
    Convert CustomerDTO to structured CustomerInfo for API response.

    Args:
        customer: CustomerDTO with normalized data

    Returns:
        CustomerInfo for API response
    """
    # Pick best available contact info
    phone = customer.phone_work or customer.phone_home or customer.phone_other
    email = customer.email_work or customer.email_home or customer.email_other

    return CustomerInfo(
        id=customer.id,
        customer_name=customer.name,
        phone=phone,
        email=email,
        city=customer.city,
        state=customer.state,
    )


# ---------------------------------------------------------------------------
# Service Item mappings: SVSLSITM -> ServiceItem
# ---------------------------------------------------------------------------

# Type alias for label lookup
LabelLookup = Callable[[int | None], str | None]


def svslsitm_to_service_item(
    item: ExcedeSVSLSITM,
    item_type_label_lookup: Optional[LabelLookup] = None,
    employee_name_lookup: Optional[LabelLookup] = None,
) -> ServiceItem:
    """
    Map SVSLSITM to ServiceItem.

    Args:
        item: SVSLSITM record from Excede
        item_type_label_lookup: Optional function to resolve item type labels from COLOOKUP
        employee_name_lookup: Optional function to resolve employee names

    Returns:
        ServiceItem for API response
    """
    item_type = _norm_int(item.itm_typ)
    item_type_label = item_type_label_lookup(item_type) if (item_type_label_lookup and item_type) else None

    emp_id = _norm_str(item.emp_id_lbr)
    emp_name = employee_name_lookup(emp_id) if (employee_name_lookup and emp_id) else None

    return ServiceItem(
        id=_norm_int(item.id) or 0,
        ops_id=_norm_int(item.ops_id),
        item_type=item_type,
        item_type_label=item_type_label,
        item_code=_norm_str(item.sv_itm),
        description=_norm_str(item.des),
        qty_shipped=_norm_float(item.qty_ship),
        qty_backorder=_norm_float(item.qty_backorder),
        price=_norm_float(item.amt_price),
        cost=_norm_float(item.amt_cost),
        hours_flat=_norm_float(item.hrs_flat) if _norm_float(item.hrs_flat) > 0 else None,
        hours_bill=_norm_float(item.hrs_bill) if _norm_float(item.hrs_bill) > 0 else None,
        hours_actual=_norm_float(item.hrs_actual) if _norm_float(item.hrs_actual) > 0 else None,
        employee_id=emp_id,
        employee_name=emp_name,
    )


# ---------------------------------------------------------------------------
# Service History mappings: SVSLS -> ServiceHistoryEntry
# ---------------------------------------------------------------------------


def svsls_to_history_entry(
    header: ExcedeSVSLS,
    operations_count: int,
    items_count: int,
    items: List[ServiceItem] = None,
    branch_name: Optional[str] = None,
    status_label_lookup: Optional[StatusLabelLookup] = None,
) -> ServiceHistoryEntry:
    """
    Map SVSLS service order header to ServiceHistoryEntry.

    Args:
        header: SVSLS record from Excede
        operations_count: Number of operations on this service order
        items_count: Number of items on this service order
        items: List of service items (parts and labor)
        branch_name: Optional branch name
        status_label_lookup: Optional function to resolve status labels

    Returns:
        ServiceHistoryEntry for API response
    """
    status_code = _norm_int(header.status) or 0
    status_label = (
        status_label_lookup(status_code) if status_label_lookup else f"Status {status_code}"
    )

    return ServiceHistoryEntry(
        # Identity
        sls_id=_norm_str(header.id) or "",
        invoice_sls_id=_norm_str(header.invoice_sls_id),
        # Dates
        date_open=_norm_dt(header.date_open),
        date_invoice=_norm_dt(header.date_invoice),
        date_create=_norm_dt(header.date_create),
        # Vehicle condition
        odometer_in=_norm_int(header.odom_in),
        odometer_out=_norm_int(header.odom_out),
        engine_hours=_norm_int(header.hrs_engine),
        # Service details
        branch_id=_norm_str(header.brn_id),
        branch_name=branch_name,
        service_type_id=_norm_str(header.sls_typ_id),
        status_code=status_code,
        status_label=status_label,
        posted=_norm_bool(header.posted),
        estimate=_norm_bool(header.estimate),
        # Counts
        operations_count=operations_count,
        items_count=items_count,
        # Financial
        amounts=ServiceOrderAmounts(
            subtotal=_norm_float(header.amt_subtotal),
            parts=_norm_float(header.amt_parts),
            labor=_norm_float(header.amt_labor),
            sublet=_norm_float(header.amt_sublet),
            misc=_norm_float(header.amt_misc),
            supplies=_norm_float(header.amt_supplies),
            diagnostic=_norm_float(header.amt_diagnostic),
            tax_1=_norm_float(header.amt_tax_1),
            tax_2=_norm_float(header.amt_tax_2),
        ),
        hours=ServiceOrderHours(
            flat=_norm_float(header.hrs_flat),
            bill=_norm_float(header.hrs_bill),
            actual=_norm_float(header.hrs_actual),
        ),
        # Items (parts and labor)
        items=items or [],
        # Reference
        ref=_norm_str(header.ref),
    )


# ---------------------------------------------------------------------------
# Cost Summary calculations
# ---------------------------------------------------------------------------


def calculate_cost_summary(
    service_history: List[ServiceHistoryEntry], date_from: Optional[date] = None, date_to: Optional[date] = None
) -> CostOfOwnershipSummary:
    """
    Calculate cost of ownership summary from service history entries.

    Args:
        service_history: List of service history entries
        date_from: Optional start date for filtering
        date_to: Optional end date for filtering

    Returns:
        CostOfOwnershipSummary with aggregated metrics
    """
    if not service_history:
        return CostOfOwnershipSummary(
            date_range=DateRange(from_date=date_from, to_date=date_to)
        )

    # Aggregate totals
    total_cost = 0.0
    total_parts = 0.0
    total_labor = 0.0
    total_sublet = 0.0
    total_misc = 0.0
    total_supplies = 0.0
    total_diagnostic = 0.0
    total_tax = 0.0
    total_hours = 0.0
    total_operations = 0
    total_items = 0

    services_by_branch: dict[str, int] = {}
    cost_by_branch: dict[str, float] = {}

    odometer_values: List[int] = []

    for entry in service_history:
        # Financial totals
        total_cost += entry.amounts.subtotal
        total_parts += entry.amounts.parts
        total_labor += entry.amounts.labor
        total_sublet += entry.amounts.sublet
        total_misc += entry.amounts.misc
        total_supplies += entry.amounts.supplies
        total_diagnostic += entry.amounts.diagnostic
        total_tax += entry.amounts.tax_1 + entry.amounts.tax_2

        # Hours
        total_hours += entry.hours.actual or entry.hours.bill or entry.hours.flat

        # Counts
        total_operations += entry.operations_count
        total_items += entry.items_count

        # Branch breakdown
        if entry.branch_id:
            services_by_branch[entry.branch_id] = services_by_branch.get(entry.branch_id, 0) + 1
            cost_by_branch[entry.branch_id] = cost_by_branch.get(entry.branch_id, 0.0) + entry.amounts.subtotal

        # Odometer tracking
        if entry.odometer_in:
            odometer_values.append(entry.odometer_in)
        if entry.odometer_out:
            odometer_values.append(entry.odometer_out)

    # Calculate averages
    num_services = len(service_history)
    avg_cost_per_service = total_cost / num_services if num_services > 0 else 0.0
    avg_parts_per_service = total_parts / num_services if num_services > 0 else 0.0
    avg_labor_per_service = total_labor / num_services if num_services > 0 else 0.0
    avg_hours_per_service = total_hours / num_services if num_services > 0 else 0.0

    # Odometer calculations
    odometer_start = min(odometer_values) if odometer_values else None
    odometer_end = max(odometer_values) if odometer_values else None
    odometer_delta = (odometer_end - odometer_start) if (odometer_start and odometer_end) else None
    cost_per_mile = (total_cost / odometer_delta) if (odometer_delta and odometer_delta > 0) else None

    return CostOfOwnershipSummary(
        # Counts
        total_services=num_services,
        total_operations=total_operations,
        total_items=total_items,
        # Financial totals
        total_cost=total_cost,
        total_parts=total_parts,
        total_labor=total_labor,
        total_sublet=total_sublet,
        total_misc=total_misc,
        total_supplies=total_supplies,
        total_diagnostic=total_diagnostic,
        total_tax=total_tax,
        # Averages
        avg_cost_per_service=avg_cost_per_service,
        avg_parts_per_service=avg_parts_per_service,
        avg_labor_per_service=avg_labor_per_service,
        # Hours
        total_hours=total_hours,
        avg_hours_per_service=avg_hours_per_service,
        # Odometer
        odometer_start=odometer_start,
        odometer_end=odometer_end,
        odometer_delta=odometer_delta,
        cost_per_mile=cost_per_mile,
        # Date range
        date_range=DateRange(from_date=date_from, to_date=date_to),
        # Breakdown by branch
        services_by_branch=services_by_branch,
        cost_by_branch=cost_by_branch,
    )
