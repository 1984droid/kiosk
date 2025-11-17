from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTCONITM")


@_attrs_define
class PTCONITM:
    id: int | Unset = UNSET
    pt_con_id: int | Unset = UNSET
    itm_typ: int | Unset = UNSET
    prt_id: None | str | Unset = UNSET
    qty_oc: float | Unset = UNSET
    qty_req: float | Unset = UNSET
    amt_cost_avg: float | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        pt_con_id = self.pt_con_id

        itm_typ = self.itm_typ

        prt_id: None | str | Unset
        if isinstance(self.prt_id, Unset):
            prt_id = UNSET
        else:
            prt_id = self.prt_id

        qty_oc = self.qty_oc

        qty_req = self.qty_req

        amt_cost_avg = self.amt_cost_avg

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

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
        if pt_con_id is not UNSET:
            field_dict["PtConId"] = pt_con_id
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if prt_id is not UNSET:
            field_dict["PrtId"] = prt_id
        if qty_oc is not UNSET:
            field_dict["QtyOC"] = qty_oc
        if qty_req is not UNSET:
            field_dict["QtyReq"] = qty_req
        if amt_cost_avg is not UNSET:
            field_dict["AmtCostAvg"] = amt_cost_avg
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        pt_con_id = d.pop("PtConId", UNSET)

        itm_typ = d.pop("ItmTyp", UNSET)

        def _parse_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_id = _parse_prt_id(d.pop("PrtId", UNSET))

        qty_oc = d.pop("QtyOC", UNSET)

        qty_req = d.pop("QtyReq", UNSET)

        amt_cost_avg = d.pop("AmtCostAvg", UNSET)

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        _date_create = d.pop("DateCreate", UNSET)
        date_create: datetime.datetime | Unset
        if isinstance(_date_create, Unset):
            date_create = UNSET
        else:
            date_create = isoparse(_date_create)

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

        ptconitm = cls(
            id=id,
            pt_con_id=pt_con_id,
            itm_typ=itm_typ,
            prt_id=prt_id,
            qty_oc=qty_oc,
            qty_req=qty_req,
            amt_cost_avg=amt_cost_avg,
            emp_id=emp_id,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return ptconitm
