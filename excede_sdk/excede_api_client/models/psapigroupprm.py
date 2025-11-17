from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSAPIGROUPPRM")


@_attrs_define
class PSAPIGROUPPRM:
    id: int | Unset = UNSET
    group_id: int | Unset = UNSET
    app_id: int | Unset = UNSET
    read: bool | Unset = UNSET
    write: bool | Unset = UNSET
    field_delete: bool | Unset = UNSET
    inactive: bool | Unset = UNSET
    update_emp_id: None | str | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        group_id = self.group_id

        app_id = self.app_id

        read = self.read

        write = self.write

        field_delete = self.field_delete

        inactive = self.inactive

        update_emp_id: None | str | Unset
        if isinstance(self.update_emp_id, Unset):
            update_emp_id = UNSET
        else:
            update_emp_id = self.update_emp_id

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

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
        if group_id is not UNSET:
            field_dict["GroupId"] = group_id
        if app_id is not UNSET:
            field_dict["AppId"] = app_id
        if read is not UNSET:
            field_dict["Read"] = read
        if write is not UNSET:
            field_dict["Write"] = write
        if field_delete is not UNSET:
            field_dict["_Delete"] = field_delete
        if inactive is not UNSET:
            field_dict["Inactive"] = inactive
        if update_emp_id is not UNSET:
            field_dict["UpdateEmpId"] = update_emp_id
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        group_id = d.pop("GroupId", UNSET)

        app_id = d.pop("AppId", UNSET)

        read = d.pop("Read", UNSET)

        write = d.pop("Write", UNSET)

        field_delete = d.pop("_Delete", UNSET)

        inactive = d.pop("Inactive", UNSET)

        def _parse_update_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        update_emp_id = _parse_update_emp_id(d.pop("UpdateEmpId", UNSET))

        _date_update = d.pop("DateUpdate", UNSET)
        date_update: datetime.datetime | Unset
        if isinstance(_date_update, Unset):
            date_update = UNSET
        else:
            date_update = isoparse(_date_update)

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

        psapigroupprm = cls(
            id=id,
            group_id=group_id,
            app_id=app_id,
            read=read,
            write=write,
            field_delete=field_delete,
            inactive=inactive,
            update_emp_id=update_emp_id,
            date_update=date_update,
            date_create=date_create,
            ts=ts,
        )

        return psapigroupprm
