"""
Kiosk data mappers - Clean DTOs for kiosk calculations

Converts raw Excede SDK models into clean, validated DTOs that can be safely
used in kiosk calculations without worrying about Unset, None, or missing fields.
"""
from __future__ import annotations

from datetime import datetime, date
from typing import Optional
from dataclasses import dataclass

from excede_sdk.excede_api_client.types import UNSET, Unset


# ---------------------------------------------------------------------------
# Normalization helpers (same pattern as service_orders.py)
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


def _norm_bool(value: int | bool | None | Unset) -> bool:
    if _is_unset(value) or value is None:
        return False
    if isinstance(value, bool):
        return value
    return bool(int(value))


def _norm_dt(value: datetime | None | Unset) -> Optional[datetime]:
    if _is_unset(value):
        return None
    return value


# ---------------------------------------------------------------------------
# Kiosk Item DTO - Clean representation of a service order item
# ---------------------------------------------------------------------------

@dataclass
class KioskItemDTO:
    """
    Clean DTO for service order items used in kiosk calculations

    All fields are guaranteed to be non-Unset and have safe defaults.
    """
    id: int
    sls_id: str
    ops_id: int

    complete: bool  # True if item is marked complete

    emp_id_lbr: Optional[str]  # Technician assigned to this item

    # Hours
    hrs_flat: float   # Estimated hours
    hrs_bill: float   # Billed hours (what customer is charged)
    hrs_actual: float  # Actual hours worked

    # Dates
    date_create: Optional[datetime]
    date_update: Optional[datetime]  # When item was last updated/completed

    # Optional fields
    description: Optional[str] = None
    item_type: Optional[int] = None


def excede_item_to_kiosk_dto(raw_item) -> KioskItemDTO:
    """
    Convert Excede SVSLSITM to clean KioskItemDTO

    Handles all Unset/None values safely.
    """
    return KioskItemDTO(
        id=_norm_int(raw_item.id) or 0,
        sls_id=_norm_str(raw_item.sls_id) or "",
        ops_id=_norm_int(raw_item.ops_id) or 0,
        complete=_norm_bool(getattr(raw_item, 'complete', 0)),
        emp_id_lbr=_norm_str(getattr(raw_item, 'emp_id_lbr', None)),
        hrs_flat=_norm_float(getattr(raw_item, 'hrs_flat', 0)),
        hrs_bill=_norm_float(getattr(raw_item, 'hrs_bill', 0)),
        hrs_actual=_norm_float(getattr(raw_item, 'hrs_actual', 0)),
        date_create=_norm_dt(getattr(raw_item, 'date_create', None)),
        date_update=_norm_dt(getattr(raw_item, 'date_update', None)),
        description=_norm_str(getattr(raw_item, 'des', None)),
        item_type=_norm_int(getattr(raw_item, 'itm_typ', None)),
    )


# ---------------------------------------------------------------------------
# Kiosk Punch DTO - Clean representation of employee time punches
# ---------------------------------------------------------------------------

@dataclass
class KioskPunchDTO:
    """
    Clean DTO for employee punches used in kiosk calculations

    All fields are guaranteed to be non-Unset and have safe defaults.
    """
    emp_id: str
    itm_typ: int  # Punch type: 362=Attendance, 365=Shop-Floor

    date_start: Optional[datetime]
    date_end: Optional[datetime]  # None if currently punched in

    parent_itm_id: Optional[int]  # Item ID if punched into specific job


def excede_punch_to_kiosk_dto(raw_punch) -> KioskPunchDTO:
    """
    Convert Excede employee punch to clean KioskPunchDTO

    Handles all Unset/None values safely.
    """
    return KioskPunchDTO(
        emp_id=_norm_str(raw_punch.emp_id) or "",
        itm_typ=_norm_int(getattr(raw_punch, 'itm_typ', None)) or 0,
        date_start=_norm_dt(getattr(raw_punch, 'date_start', None)),
        date_end=_norm_dt(getattr(raw_punch, 'date_end', None)),
        parent_itm_id=_norm_int(getattr(raw_punch, 'parent_itm_id', None)),
    )


# ---------------------------------------------------------------------------
# Kiosk Header DTO - Simplified header for kiosk needs
# ---------------------------------------------------------------------------

@dataclass
class KioskHeaderDTO:
    """
    Simplified header DTO for kiosk calculations

    Only includes fields needed for kiosk dashboards.
    """
    sls_id: str
    brn_id: Optional[str]

    cus_name: Optional[str]
    unt_id: Optional[str]  # Vehicle/unit identifier

    date_promise: Optional[datetime]
    date_invoice: Optional[datetime]

    estimate: bool  # True if this is an estimate (not a real work order)
    posted: bool   # True if invoiced/closed


def excede_header_to_kiosk_dto(raw_header) -> KioskHeaderDTO:
    """
    Convert Excede SVSLS header to simplified KioskHeaderDTO

    Handles all Unset/None values safely.
    """
    return KioskHeaderDTO(
        sls_id=_norm_str(raw_header.id) or "",
        brn_id=_norm_str(getattr(raw_header, 'brn_id', None)),
        cus_name=_norm_str(getattr(raw_header, 'cus_name', None)),
        unt_id=_norm_str(getattr(raw_header, 'unt_id', None)),
        date_promise=_norm_dt(getattr(raw_header, 'date_promise', None)),
        date_invoice=_norm_dt(getattr(raw_header, 'date_invoice', None)),
        estimate=_norm_bool(getattr(raw_header, 'estimate', 0)),
        posted=_norm_bool(getattr(raw_header, 'posted', 0)),
    )


# ---------------------------------------------------------------------------
# Batch conversion utilities
# ---------------------------------------------------------------------------

def convert_items_to_dtos(raw_items: list) -> list[KioskItemDTO]:
    """Convert a list of raw Excede items to clean DTOs"""
    return [excede_item_to_kiosk_dto(item) for item in raw_items]


def convert_punches_to_dtos(raw_punches: list) -> list[KioskPunchDTO]:
    """Convert a list of raw Excede punches to clean DTOs"""
    return [excede_punch_to_kiosk_dto(punch) for punch in raw_punches]


def convert_headers_to_dtos(raw_headers: list) -> list[KioskHeaderDTO]:
    """Convert a list of raw Excede headers to clean DTOs"""
    return [excede_header_to_kiosk_dto(header) for header in raw_headers]
