from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="LRCONITM")


@_attrs_define
class LRCONITM:
    id: int | Unset = UNSET
    con_id: None | str | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    itm_typ: int | Unset = UNSET
    skip: int | Unset = UNSET
    cod_id: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    amt_price: float | Unset = UNSET
    amt_cost: float | Unset = UNSET
    qty_usage: float | Unset = UNSET
    uom: None | str | Unset = UNSET
    tax_id: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        con_id: None | str | Unset
        if isinstance(self.con_id, Unset):
            con_id = UNSET
        else:
            con_id = self.con_id

        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        itm_typ = self.itm_typ

        skip = self.skip

        cod_id: None | str | Unset
        if isinstance(self.cod_id, Unset):
            cod_id = UNSET
        else:
            cod_id = self.cod_id

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        amt_price = self.amt_price

        amt_cost = self.amt_cost

        qty_usage = self.qty_usage

        uom: None | str | Unset
        if isinstance(self.uom, Unset):
            uom = UNSET
        else:
            uom = self.uom

        tax_id: None | str | Unset
        if isinstance(self.tax_id, Unset):
            tax_id = UNSET
        else:
            tax_id = self.tax_id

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
        if con_id is not UNSET:
            field_dict["ConId"] = con_id
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if skip is not UNSET:
            field_dict["Skip"] = skip
        if cod_id is not UNSET:
            field_dict["CodId"] = cod_id
        if des is not UNSET:
            field_dict["Des"] = des
        if amt_price is not UNSET:
            field_dict["AmtPrice"] = amt_price
        if amt_cost is not UNSET:
            field_dict["AmtCost"] = amt_cost
        if qty_usage is not UNSET:
            field_dict["QtyUsage"] = qty_usage
        if uom is not UNSET:
            field_dict["Uom"] = uom
        if tax_id is not UNSET:
            field_dict["TaxId"] = tax_id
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

        def _parse_con_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        con_id = _parse_con_id(d.pop("ConId", UNSET))

        def _parse_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id = _parse_unt_id(d.pop("UntId", UNSET))

        itm_typ = d.pop("ItmTyp", UNSET)

        skip = d.pop("Skip", UNSET)

        def _parse_cod_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cod_id = _parse_cod_id(d.pop("CodId", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        amt_price = d.pop("AmtPrice", UNSET)

        amt_cost = d.pop("AmtCost", UNSET)

        qty_usage = d.pop("QtyUsage", UNSET)

        def _parse_uom(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        uom = _parse_uom(d.pop("Uom", UNSET))

        def _parse_tax_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_id = _parse_tax_id(d.pop("TaxId", UNSET))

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

        lrconitm = cls(
            id=id,
            con_id=con_id,
            unt_id=unt_id,
            itm_typ=itm_typ,
            skip=skip,
            cod_id=cod_id,
            des=des,
            amt_price=amt_price,
            amt_cost=amt_cost,
            qty_usage=qty_usage,
            uom=uom,
            tax_id=tax_id,
            emp_id=emp_id,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return lrconitm
