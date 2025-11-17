from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="FLSLSITM")


@_attrs_define
class FLSLSITM:
    id: int | Unset = UNSET
    sls_id: None | str | Unset = UNSET
    itm_typ: int | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    odom: int | Unset = UNSET
    fuel_itm: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    amt_price: float | Unset = UNSET
    amt_price_suggest: float | Unset = UNSET
    amt_cost: float | Unset = UNSET
    qty_ship: float | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        sls_id: None | str | Unset
        if isinstance(self.sls_id, Unset):
            sls_id = UNSET
        else:
            sls_id = self.sls_id

        itm_typ = self.itm_typ

        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        odom = self.odom

        fuel_itm: None | str | Unset
        if isinstance(self.fuel_itm, Unset):
            fuel_itm = UNSET
        else:
            fuel_itm = self.fuel_itm

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        amt_price = self.amt_price

        amt_price_suggest = self.amt_price_suggest

        amt_cost = self.amt_cost

        qty_ship = self.qty_ship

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
        if sls_id is not UNSET:
            field_dict["SlsId"] = sls_id
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if odom is not UNSET:
            field_dict["Odom"] = odom
        if fuel_itm is not UNSET:
            field_dict["FuelItm"] = fuel_itm
        if des is not UNSET:
            field_dict["Des"] = des
        if amt_price is not UNSET:
            field_dict["AmtPrice"] = amt_price
        if amt_price_suggest is not UNSET:
            field_dict["AmtPriceSuggest"] = amt_price_suggest
        if amt_cost is not UNSET:
            field_dict["AmtCost"] = amt_cost
        if qty_ship is not UNSET:
            field_dict["QtyShip"] = qty_ship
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

        def _parse_sls_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_id = _parse_sls_id(d.pop("SlsId", UNSET))

        itm_typ = d.pop("ItmTyp", UNSET)

        def _parse_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id = _parse_unt_id(d.pop("UntId", UNSET))

        odom = d.pop("Odom", UNSET)

        def _parse_fuel_itm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fuel_itm = _parse_fuel_itm(d.pop("FuelItm", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        amt_price = d.pop("AmtPrice", UNSET)

        amt_price_suggest = d.pop("AmtPriceSuggest", UNSET)

        amt_cost = d.pop("AmtCost", UNSET)

        qty_ship = d.pop("QtyShip", UNSET)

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

        flslsitm = cls(
            id=id,
            sls_id=sls_id,
            itm_typ=itm_typ,
            unt_id=unt_id,
            odom=odom,
            fuel_itm=fuel_itm,
            des=des,
            amt_price=amt_price,
            amt_price_suggest=amt_price_suggest,
            amt_cost=amt_cost,
            qty_ship=qty_ship,
            emp_id=emp_id,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return flslsitm
