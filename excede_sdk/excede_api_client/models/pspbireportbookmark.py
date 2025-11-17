from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSPBIREPORTBOOKMARK")


@_attrs_define
class PSPBIREPORTBOOKMARK:
    id: int | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    power_bi_workspace_id: None | str | Unset = UNSET
    report_name: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    data: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        power_bi_workspace_id: None | str | Unset
        if isinstance(self.power_bi_workspace_id, Unset):
            power_bi_workspace_id = UNSET
        else:
            power_bi_workspace_id = self.power_bi_workspace_id

        report_name: None | str | Unset
        if isinstance(self.report_name, Unset):
            report_name = UNSET
        else:
            report_name = self.report_name

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        data: None | str | Unset
        if isinstance(self.data, Unset):
            data = UNSET
        else:
            data = self.data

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
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if power_bi_workspace_id is not UNSET:
            field_dict["PowerBiWorkspaceId"] = power_bi_workspace_id
        if report_name is not UNSET:
            field_dict["ReportName"] = report_name
        if name is not UNSET:
            field_dict["Name"] = name
        if data is not UNSET:
            field_dict["Data"] = data
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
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

        def _parse_power_bi_workspace_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        power_bi_workspace_id = _parse_power_bi_workspace_id(d.pop("PowerBiWorkspaceId", UNSET))

        def _parse_report_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        report_name = _parse_report_name(d.pop("ReportName", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        def _parse_data(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        data = _parse_data(d.pop("Data", UNSET))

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

        pspbireportbookmark = cls(
            id=id,
            emp_id=emp_id,
            power_bi_workspace_id=power_bi_workspace_id,
            report_name=report_name,
            name=name,
            data=data,
            date_create=date_create,
            ts=ts,
        )

        return pspbireportbookmark
