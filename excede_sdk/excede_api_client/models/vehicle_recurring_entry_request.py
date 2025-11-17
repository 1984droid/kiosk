from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="VehicleRecurringEntryRequest")


@_attrs_define
class VehicleRecurringEntryRequest:
    je_id: int | Unset = UNSET
    rcr_id: None | str | Unset = UNSET
    ref: None | str | Unset = UNSET
    trm_id: None | str | Unset = UNSET
    date_prev: datetime.datetime | Unset = UNSET
    date_next: datetime.datetime | Unset = UNSET
    date_end: datetime.datetime | Unset = UNSET
    months: int | Unset = UNSET
    itm_amt: float | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    mca_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        je_id = self.je_id

        rcr_id: None | str | Unset
        if isinstance(self.rcr_id, Unset):
            rcr_id = UNSET
        else:
            rcr_id = self.rcr_id

        ref: None | str | Unset
        if isinstance(self.ref, Unset):
            ref = UNSET
        else:
            ref = self.ref

        trm_id: None | str | Unset
        if isinstance(self.trm_id, Unset):
            trm_id = UNSET
        else:
            trm_id = self.trm_id

        date_prev: str | Unset = UNSET
        if not isinstance(self.date_prev, Unset):
            date_prev = self.date_prev.isoformat()

        date_next: str | Unset = UNSET
        if not isinstance(self.date_next, Unset):
            date_next = self.date_next.isoformat()

        date_end: str | Unset = UNSET
        if not isinstance(self.date_end, Unset):
            date_end = self.date_end.isoformat()

        months = self.months

        itm_amt = self.itm_amt

        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        mca_id: None | str | Unset
        if isinstance(self.mca_id, Unset):
            mca_id = UNSET
        else:
            mca_id = self.mca_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if je_id is not UNSET:
            field_dict["JeId"] = je_id
        if rcr_id is not UNSET:
            field_dict["RcrId"] = rcr_id
        if ref is not UNSET:
            field_dict["Ref"] = ref
        if trm_id is not UNSET:
            field_dict["TrmId"] = trm_id
        if date_prev is not UNSET:
            field_dict["DatePrev"] = date_prev
        if date_next is not UNSET:
            field_dict["DateNext"] = date_next
        if date_end is not UNSET:
            field_dict["DateEnd"] = date_end
        if months is not UNSET:
            field_dict["Months"] = months
        if itm_amt is not UNSET:
            field_dict["ItmAmt"] = itm_amt
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if mca_id is not UNSET:
            field_dict["McaId"] = mca_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        je_id = d.pop("JeId", UNSET)

        def _parse_rcr_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rcr_id = _parse_rcr_id(d.pop("RcrId", UNSET))

        def _parse_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ref = _parse_ref(d.pop("Ref", UNSET))

        def _parse_trm_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trm_id = _parse_trm_id(d.pop("TrmId", UNSET))

        _date_prev = d.pop("DatePrev", UNSET)
        date_prev: datetime.datetime | Unset
        if isinstance(_date_prev, Unset):
            date_prev = UNSET
        else:
            date_prev = isoparse(_date_prev)

        _date_next = d.pop("DateNext", UNSET)
        date_next: datetime.datetime | Unset
        if isinstance(_date_next, Unset):
            date_next = UNSET
        else:
            date_next = isoparse(_date_next)

        _date_end = d.pop("DateEnd", UNSET)
        date_end: datetime.datetime | Unset
        if isinstance(_date_end, Unset):
            date_end = UNSET
        else:
            date_end = isoparse(_date_end)

        months = d.pop("Months", UNSET)

        itm_amt = d.pop("ItmAmt", UNSET)

        def _parse_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id = _parse_unt_id(d.pop("UntId", UNSET))

        def _parse_mca_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id = _parse_mca_id(d.pop("McaId", UNSET))

        vehicle_recurring_entry_request = cls(
            je_id=je_id,
            rcr_id=rcr_id,
            ref=ref,
            trm_id=trm_id,
            date_prev=date_prev,
            date_next=date_next,
            date_end=date_end,
            months=months,
            itm_amt=itm_amt,
            unt_id=unt_id,
            mca_id=mca_id,
        )

        return vehicle_recurring_entry_request
