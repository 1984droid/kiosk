from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTLOST")


@_attrs_define
class PTLOST:
    id: int | Unset = UNSET
    pt_itm: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    qty_ship: float | Unset = UNSET
    status: int | Unset = UNSET
    reason: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        pt_itm: None | str | Unset
        if isinstance(self.pt_itm, Unset):
            pt_itm = UNSET
        else:
            pt_itm = self.pt_itm

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        qty_ship = self.qty_ship

        status = self.status

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if pt_itm is not UNSET:
            field_dict["PtItm"] = pt_itm
        if des is not UNSET:
            field_dict["Des"] = des
        if qty_ship is not UNSET:
            field_dict["QtyShip"] = qty_ship
        if status is not UNSET:
            field_dict["Status"] = status
        if reason is not UNSET:
            field_dict["Reason"] = reason
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_pt_itm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pt_itm = _parse_pt_itm(d.pop("PtItm", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        qty_ship = d.pop("QtyShip", UNSET)

        status = d.pop("Status", UNSET)

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("Reason", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        _date_create = d.pop("DateCreate", UNSET)
        date_create: datetime.datetime | Unset
        if isinstance(_date_create, Unset):
            date_create = UNSET
        else:
            date_create = isoparse(_date_create)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        ptlost = cls(
            id=id,
            pt_itm=pt_itm,
            des=des,
            qty_ship=qty_ship,
            status=status,
            reason=reason,
            emp_id=emp_id,
            brn_id=brn_id,
            date_create=date_create,
            ts=ts,
        )

        return ptlost
