from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COLOG")


@_attrs_define
class COLOG:
    id: int | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    deleted: int | Unset = UNSET
    table_name: None | str | Unset = UNSET
    primary_key: None | str | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        deleted = self.deleted

        table_name: None | str | Unset
        if isinstance(self.table_name, Unset):
            table_name = UNSET
        else:
            table_name = self.table_name

        primary_key: None | str | Unset
        if isinstance(self.primary_key, Unset):
            primary_key = UNSET
        else:
            primary_key = self.primary_key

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
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if deleted is not UNSET:
            field_dict["Deleted"] = deleted
        if table_name is not UNSET:
            field_dict["TableName"] = table_name
        if primary_key is not UNSET:
            field_dict["PrimaryKey"] = primary_key
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        deleted = d.pop("Deleted", UNSET)

        def _parse_table_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        table_name = _parse_table_name(d.pop("TableName", UNSET))

        def _parse_primary_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        primary_key = _parse_primary_key(d.pop("PrimaryKey", UNSET))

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

        colog = cls(
            id=id,
            emp_id=emp_id,
            deleted=deleted,
            table_name=table_name,
            primary_key=primary_key,
            date_update=date_update,
            ts=ts,
        )

        return colog
