from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTADJ")


@_attrs_define
class PTADJ:
    id: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    count_items: int | Unset = UNSET
    je_id: int | Unset = UNSET
    posted: int | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    date_count: datetime.datetime | None | Unset = UNSET
    count_adj_id: None | str | Unset = UNSET
    status: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    type_: int | Unset = UNSET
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

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        count_items = self.count_items

        je_id = self.je_id

        posted = self.posted

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        date_count: None | str | Unset
        if isinstance(self.date_count, Unset):
            date_count = UNSET
        elif isinstance(self.date_count, datetime.datetime):
            date_count = self.date_count.isoformat()
        else:
            date_count = self.date_count

        count_adj_id: None | str | Unset
        if isinstance(self.count_adj_id, Unset):
            count_adj_id = UNSET
        else:
            count_adj_id = self.count_adj_id

        status = self.status

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        type_ = self.type_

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
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if count_items is not UNSET:
            field_dict["CountItems"] = count_items
        if je_id is not UNSET:
            field_dict["JeId"] = je_id
        if posted is not UNSET:
            field_dict["Posted"] = posted
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if date_count is not UNSET:
            field_dict["DateCount"] = date_count
        if count_adj_id is not UNSET:
            field_dict["CountAdjId"] = count_adj_id
        if status is not UNSET:
            field_dict["Status"] = status
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if type_ is not UNSET:
            field_dict["Type"] = type_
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

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        count_items = d.pop("CountItems", UNSET)

        je_id = d.pop("JeId", UNSET)

        posted = d.pop("Posted", UNSET)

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

        def _parse_date_count(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_count_type_0 = isoparse(data)

                return date_count_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_count = _parse_date_count(d.pop("DateCount", UNSET))

        def _parse_count_adj_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        count_adj_id = _parse_count_adj_id(d.pop("CountAdjId", UNSET))

        status = d.pop("Status", UNSET)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        type_ = d.pop("Type", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        ptadj = cls(
            id=id,
            des=des,
            emp_id=emp_id,
            count_items=count_items,
            je_id=je_id,
            posted=posted,
            date_create=date_create,
            date_update=date_update,
            date_count=date_count,
            count_adj_id=count_adj_id,
            status=status,
            brn_id=brn_id,
            type_=type_,
            ts=ts,
        )

        return ptadj
