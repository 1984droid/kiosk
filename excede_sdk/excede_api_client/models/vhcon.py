from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="VHCON")


@_attrs_define
class VHCON:
    id: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    term: int | Unset = UNSET
    mileage: int | Unset = UNSET
    amt_deductible: float | Unset = UNSET
    notes: None | str | Unset = UNSET
    amt_price: float | Unset = UNSET
    amt_cost_vendor: float | Unset = UNSET
    amt_cost_internal: float | Unset = UNSET
    count_items: int | Unset = UNSET
    inactive: int | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        term = self.term

        mileage = self.mileage

        amt_deductible = self.amt_deductible

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        amt_price = self.amt_price

        amt_cost_vendor = self.amt_cost_vendor

        amt_cost_internal = self.amt_cost_internal

        count_items = self.count_items

        inactive = self.inactive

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
        if des is not UNSET:
            field_dict["Des"] = des
        if term is not UNSET:
            field_dict["Term"] = term
        if mileage is not UNSET:
            field_dict["Mileage"] = mileage
        if amt_deductible is not UNSET:
            field_dict["AmtDeductible"] = amt_deductible
        if notes is not UNSET:
            field_dict["Notes"] = notes
        if amt_price is not UNSET:
            field_dict["AmtPrice"] = amt_price
        if amt_cost_vendor is not UNSET:
            field_dict["AmtCostVendor"] = amt_cost_vendor
        if amt_cost_internal is not UNSET:
            field_dict["AmtCostInternal"] = amt_cost_internal
        if count_items is not UNSET:
            field_dict["CountItems"] = count_items
        if inactive is not UNSET:
            field_dict["Inactive"] = inactive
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

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("Id", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        term = d.pop("Term", UNSET)

        mileage = d.pop("Mileage", UNSET)

        amt_deductible = d.pop("AmtDeductible", UNSET)

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("Notes", UNSET))

        amt_price = d.pop("AmtPrice", UNSET)

        amt_cost_vendor = d.pop("AmtCostVendor", UNSET)

        amt_cost_internal = d.pop("AmtCostInternal", UNSET)

        count_items = d.pop("CountItems", UNSET)

        inactive = d.pop("Inactive", UNSET)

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

        vhcon = cls(
            id=id,
            des=des,
            term=term,
            mileage=mileage,
            amt_deductible=amt_deductible,
            notes=notes,
            amt_price=amt_price,
            amt_cost_vendor=amt_cost_vendor,
            amt_cost_internal=amt_cost_internal,
            count_items=count_items,
            inactive=inactive,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return vhcon
