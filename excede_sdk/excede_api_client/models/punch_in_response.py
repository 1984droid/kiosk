from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PunchInResponse")


@_attrs_define
class PunchInResponse:
    emp_id: None | str | Unset = UNSET
    punch_in_date: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        punch_in_date: str | Unset = UNSET
        if not isinstance(self.punch_in_date, Unset):
            punch_in_date = self.punch_in_date.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if punch_in_date is not UNSET:
            field_dict["PunchInDate"] = punch_in_date

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        _punch_in_date = d.pop("PunchInDate", UNSET)
        punch_in_date: datetime.datetime | Unset
        if isinstance(_punch_in_date, Unset):
            punch_in_date = UNSET
        else:
            punch_in_date = isoparse(_punch_in_date)

        punch_in_response = cls(
            emp_id=emp_id,
            punch_in_date=punch_in_date,
        )

        return punch_in_response
