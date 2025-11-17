from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="LRCHG")


@_attrs_define
class LRCHG:
    id: int | Unset = UNSET
    itm_typ: int | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    fleet_unt_id: None | str | Unset = UNSET
    odom: int | Unset = UNSET
    qty: float | Unset = UNSET
    amt: float | Unset = UNSET
    chg_itm: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        itm_typ = self.itm_typ

        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        fleet_unt_id: None | str | Unset
        if isinstance(self.fleet_unt_id, Unset):
            fleet_unt_id = UNSET
        else:
            fleet_unt_id = self.fleet_unt_id

        odom = self.odom

        qty = self.qty

        amt = self.amt

        chg_itm: None | str | Unset
        if isinstance(self.chg_itm, Unset):
            chg_itm = UNSET
        else:
            chg_itm = self.chg_itm

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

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
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if fleet_unt_id is not UNSET:
            field_dict["FleetUntId"] = fleet_unt_id
        if odom is not UNSET:
            field_dict["Odom"] = odom
        if qty is not UNSET:
            field_dict["Qty"] = qty
        if amt is not UNSET:
            field_dict["Amt"] = amt
        if chg_itm is not UNSET:
            field_dict["ChgItm"] = chg_itm
        if des is not UNSET:
            field_dict["Des"] = des
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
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

        itm_typ = d.pop("ItmTyp", UNSET)

        def _parse_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id = _parse_unt_id(d.pop("UntId", UNSET))

        def _parse_fleet_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fleet_unt_id = _parse_fleet_unt_id(d.pop("FleetUntId", UNSET))

        odom = d.pop("Odom", UNSET)

        qty = d.pop("Qty", UNSET)

        amt = d.pop("Amt", UNSET)

        def _parse_chg_itm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        chg_itm = _parse_chg_itm(d.pop("ChgItm", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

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

        lrchg = cls(
            id=id,
            itm_typ=itm_typ,
            unt_id=unt_id,
            fleet_unt_id=fleet_unt_id,
            odom=odom,
            qty=qty,
            amt=amt,
            chg_itm=chg_itm,
            des=des,
            brn_id=brn_id,
            emp_id=emp_id,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return lrchg
