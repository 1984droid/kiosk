from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="LRBILITM")


@_attrs_define
class LRBILITM:
    id: int | Unset = UNSET
    parent_itm_id: int | Unset = UNSET
    itm_typ: int | Unset = UNSET
    cod_id: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    amt_price: float | Unset = UNSET
    amt_cost: float | Unset = UNSET
    qty_usage: float | Unset = UNSET
    uom: None | str | Unset = UNSET
    date_beg: datetime.datetime | Unset = UNSET
    date_end: datetime.datetime | Unset = UNSET
    odom_beg: int | Unset = UNSET
    odom_end: int | Unset = UNSET
    tax_id: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        parent_itm_id = self.parent_itm_id

        itm_typ = self.itm_typ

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

        date_beg: str | Unset = UNSET
        if not isinstance(self.date_beg, Unset):
            date_beg = self.date_beg.isoformat()

        date_end: str | Unset = UNSET
        if not isinstance(self.date_end, Unset):
            date_end = self.date_end.isoformat()

        odom_beg = self.odom_beg

        odom_end = self.odom_end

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
        if parent_itm_id is not UNSET:
            field_dict["ParentItmId"] = parent_itm_id
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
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
        if date_beg is not UNSET:
            field_dict["DateBeg"] = date_beg
        if date_end is not UNSET:
            field_dict["DateEnd"] = date_end
        if odom_beg is not UNSET:
            field_dict["OdomBeg"] = odom_beg
        if odom_end is not UNSET:
            field_dict["OdomEnd"] = odom_end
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

        parent_itm_id = d.pop("ParentItmId", UNSET)

        itm_typ = d.pop("ItmTyp", UNSET)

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

        _date_beg = d.pop("DateBeg", UNSET)
        date_beg: datetime.datetime | Unset
        if isinstance(_date_beg, Unset):
            date_beg = UNSET
        else:
            date_beg = isoparse(_date_beg)

        _date_end = d.pop("DateEnd", UNSET)
        date_end: datetime.datetime | Unset
        if isinstance(_date_end, Unset):
            date_end = UNSET
        else:
            date_end = isoparse(_date_end)

        odom_beg = d.pop("OdomBeg", UNSET)

        odom_end = d.pop("OdomEnd", UNSET)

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

        lrbilitm = cls(
            id=id,
            parent_itm_id=parent_itm_id,
            itm_typ=itm_typ,
            cod_id=cod_id,
            des=des,
            amt_price=amt_price,
            amt_cost=amt_cost,
            qty_usage=qty_usage,
            uom=uom,
            date_beg=date_beg,
            date_end=date_end,
            odom_beg=odom_beg,
            odom_end=odom_end,
            tax_id=tax_id,
            emp_id=emp_id,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return lrbilitm
