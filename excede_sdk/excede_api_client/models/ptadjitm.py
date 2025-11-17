from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTADJITM")


@_attrs_define
class PTADJITM:
    id: int | Unset = UNSET
    adj_id: None | str | Unset = UNSET
    itm_typ: int | Unset = UNSET
    pt_itm: None | str | Unset = UNSET
    qty_old: float | Unset = UNSET
    qty_new: float | Unset = UNSET
    qty_var: float | Unset = UNSET
    amt_cost_old: float | Unset = UNSET
    amt_cost_new: float | Unset = UNSET
    amt_cost_var: float | Unset = UNSET
    valid: int | Unset = UNSET
    relative_var: int | Unset = UNSET
    bin_id: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        adj_id: None | str | Unset
        if isinstance(self.adj_id, Unset):
            adj_id = UNSET
        else:
            adj_id = self.adj_id

        itm_typ = self.itm_typ

        pt_itm: None | str | Unset
        if isinstance(self.pt_itm, Unset):
            pt_itm = UNSET
        else:
            pt_itm = self.pt_itm

        qty_old = self.qty_old

        qty_new = self.qty_new

        qty_var = self.qty_var

        amt_cost_old = self.amt_cost_old

        amt_cost_new = self.amt_cost_new

        amt_cost_var = self.amt_cost_var

        valid = self.valid

        relative_var = self.relative_var

        bin_id: None | str | Unset
        if isinstance(self.bin_id, Unset):
            bin_id = UNSET
        else:
            bin_id = self.bin_id

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if adj_id is not UNSET:
            field_dict["AdjId"] = adj_id
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if pt_itm is not UNSET:
            field_dict["PtItm"] = pt_itm
        if qty_old is not UNSET:
            field_dict["QtyOld"] = qty_old
        if qty_new is not UNSET:
            field_dict["QtyNew"] = qty_new
        if qty_var is not UNSET:
            field_dict["QtyVar"] = qty_var
        if amt_cost_old is not UNSET:
            field_dict["AmtCostOld"] = amt_cost_old
        if amt_cost_new is not UNSET:
            field_dict["AmtCostNew"] = amt_cost_new
        if amt_cost_var is not UNSET:
            field_dict["AmtCostVar"] = amt_cost_var
        if valid is not UNSET:
            field_dict["Valid"] = valid
        if relative_var is not UNSET:
            field_dict["RelativeVar"] = relative_var
        if bin_id is not UNSET:
            field_dict["BinId"] = bin_id
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_adj_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        adj_id = _parse_adj_id(d.pop("AdjId", UNSET))

        itm_typ = d.pop("ItmTyp", UNSET)

        def _parse_pt_itm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pt_itm = _parse_pt_itm(d.pop("PtItm", UNSET))

        qty_old = d.pop("QtyOld", UNSET)

        qty_new = d.pop("QtyNew", UNSET)

        qty_var = d.pop("QtyVar", UNSET)

        amt_cost_old = d.pop("AmtCostOld", UNSET)

        amt_cost_new = d.pop("AmtCostNew", UNSET)

        amt_cost_var = d.pop("AmtCostVar", UNSET)

        valid = d.pop("Valid", UNSET)

        relative_var = d.pop("RelativeVar", UNSET)

        def _parse_bin_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bin_id = _parse_bin_id(d.pop("BinId", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        _date_update = d.pop("DateUpdate", UNSET)
        date_update: datetime.datetime | Unset
        if isinstance(_date_update, Unset):
            date_update = UNSET
        else:
            date_update = isoparse(_date_update)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        ptadjitm = cls(
            id=id,
            adj_id=adj_id,
            itm_typ=itm_typ,
            pt_itm=pt_itm,
            qty_old=qty_old,
            qty_new=qty_new,
            qty_var=qty_var,
            amt_cost_old=amt_cost_old,
            amt_cost_new=amt_cost_new,
            amt_cost_var=amt_cost_var,
            valid=valid,
            relative_var=relative_var,
            bin_id=bin_id,
            emp_id=emp_id,
            date_update=date_update,
            ts=ts,
        )

        return ptadjitm
