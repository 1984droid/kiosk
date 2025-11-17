from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="SVLBRPRI")


@_attrs_define
class SVLBRPRI:
    id: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    lbr_id: None | str | Unset = UNSET
    sls_typ_id: None | str | Unset = UNSET
    formula: None | str | Unset = UNSET
    date_start: datetime.datetime | Unset = UNSET
    date_end: datetime.datetime | Unset = UNSET
    price_lock: int | Unset = UNSET
    hrs_bill_mul: float | Unset = UNSET
    cur_exch: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        lbr_id: None | str | Unset
        if isinstance(self.lbr_id, Unset):
            lbr_id = UNSET
        else:
            lbr_id = self.lbr_id

        sls_typ_id: None | str | Unset
        if isinstance(self.sls_typ_id, Unset):
            sls_typ_id = UNSET
        else:
            sls_typ_id = self.sls_typ_id

        formula: None | str | Unset
        if isinstance(self.formula, Unset):
            formula = UNSET
        else:
            formula = self.formula

        date_start: str | Unset = UNSET
        if not isinstance(self.date_start, Unset):
            date_start = self.date_start.isoformat()

        date_end: str | Unset = UNSET
        if not isinstance(self.date_end, Unset):
            date_end = self.date_end.isoformat()

        price_lock = self.price_lock

        hrs_bill_mul = self.hrs_bill_mul

        cur_exch = self.cur_exch

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if lbr_id is not UNSET:
            field_dict["LbrId"] = lbr_id
        if sls_typ_id is not UNSET:
            field_dict["SlsTypId"] = sls_typ_id
        if formula is not UNSET:
            field_dict["Formula"] = formula
        if date_start is not UNSET:
            field_dict["DateStart"] = date_start
        if date_end is not UNSET:
            field_dict["DateEnd"] = date_end
        if price_lock is not UNSET:
            field_dict["PriceLock"] = price_lock
        if hrs_bill_mul is not UNSET:
            field_dict["HrsBillMul"] = hrs_bill_mul
        if cur_exch is not UNSET:
            field_dict["CurExch"] = cur_exch
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        def _parse_lbr_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lbr_id = _parse_lbr_id(d.pop("LbrId", UNSET))

        def _parse_sls_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_typ_id = _parse_sls_typ_id(d.pop("SlsTypId", UNSET))

        def _parse_formula(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula = _parse_formula(d.pop("Formula", UNSET))

        _date_start = d.pop("DateStart", UNSET)
        date_start: datetime.datetime | Unset
        if isinstance(_date_start, Unset):
            date_start = UNSET
        else:
            date_start = isoparse(_date_start)

        _date_end = d.pop("DateEnd", UNSET)
        date_end: datetime.datetime | Unset
        if isinstance(_date_end, Unset):
            date_end = UNSET
        else:
            date_end = isoparse(_date_end)

        price_lock = d.pop("PriceLock", UNSET)

        hrs_bill_mul = d.pop("HrsBillMul", UNSET)

        cur_exch = d.pop("CurExch", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        svlbrpri = cls(
            id=id,
            brn_id=brn_id,
            cus_id=cus_id,
            lbr_id=lbr_id,
            sls_typ_id=sls_typ_id,
            formula=formula,
            date_start=date_start,
            date_end=date_end,
            price_lock=price_lock,
            hrs_bill_mul=hrs_bill_mul,
            cur_exch=cur_exch,
            ts=ts,
        )

        return svlbrpri
