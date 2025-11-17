from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSPBIDASH")


@_attrs_define
class PSPBIDASH:
    dash_id: UUID | Unset = UNSET
    name: None | str | Unset = UNSET
    section: None | str | Unset = UNSET
    layout: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | None | Unset = UNSET
    update_emp_id: None | str | Unset = UNSET
    is_active: int | Unset = UNSET
    is_standard: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        dash_id: str | Unset = UNSET
        if not isinstance(self.dash_id, Unset):
            dash_id = str(self.dash_id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        section: None | str | Unset
        if isinstance(self.section, Unset):
            section = UNSET
        else:
            section = self.section

        layout: None | str | Unset
        if isinstance(self.layout, Unset):
            layout = UNSET
        else:
            layout = self.layout

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: None | str | Unset
        if isinstance(self.date_update, Unset):
            date_update = UNSET
        elif isinstance(self.date_update, datetime.datetime):
            date_update = self.date_update.isoformat()
        else:
            date_update = self.date_update

        update_emp_id: None | str | Unset
        if isinstance(self.update_emp_id, Unset):
            update_emp_id = UNSET
        else:
            update_emp_id = self.update_emp_id

        is_active = self.is_active

        is_standard = self.is_standard

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if dash_id is not UNSET:
            field_dict["DashId"] = dash_id
        if name is not UNSET:
            field_dict["Name"] = name
        if section is not UNSET:
            field_dict["Section"] = section
        if layout is not UNSET:
            field_dict["Layout"] = layout
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if update_emp_id is not UNSET:
            field_dict["UpdateEmpId"] = update_emp_id
        if is_active is not UNSET:
            field_dict["IsActive"] = is_active
        if is_standard is not UNSET:
            field_dict["IsStandard"] = is_standard
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _dash_id = d.pop("DashId", UNSET)
        dash_id: UUID | Unset
        if isinstance(_dash_id, Unset):
            dash_id = UNSET
        else:
            dash_id = UUID(_dash_id)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        def _parse_section(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        section = _parse_section(d.pop("Section", UNSET))

        def _parse_layout(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        layout = _parse_layout(d.pop("Layout", UNSET))

        _date_create = d.pop("DateCreate", UNSET)
        date_create: datetime.datetime | Unset
        if isinstance(_date_create, Unset):
            date_create = UNSET
        else:
            date_create = isoparse(_date_create)

        def _parse_date_update(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_update_type_0 = isoparse(data)

                return date_update_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_update = _parse_date_update(d.pop("DateUpdate", UNSET))

        def _parse_update_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        update_emp_id = _parse_update_emp_id(d.pop("UpdateEmpId", UNSET))

        is_active = d.pop("IsActive", UNSET)

        is_standard = d.pop("IsStandard", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        pspbidash = cls(
            dash_id=dash_id,
            name=name,
            section=section,
            layout=layout,
            date_create=date_create,
            date_update=date_update,
            update_emp_id=update_emp_id,
            is_active=is_active,
            is_standard=is_standard,
            ts=ts,
        )

        return pspbidash
