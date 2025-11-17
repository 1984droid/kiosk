from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PunchInRequest")


@_attrs_define
class PunchInRequest:
    emp_id: str
    punch_type_id: int
    """ 362 = Attendance, 363 = Break-Time, 364 = Other, 365 = Shop-Floor (Job) """
    labor_item_id: int | Unset = UNSET
    description: None | str | Unset = UNSET
    reason: None | str | Unset = UNSET
    punch_in_date: datetime.datetime | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        emp_id = self.emp_id

        punch_type_id = self.punch_type_id

        labor_item_id = self.labor_item_id

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        punch_in_date: None | str | Unset
        if isinstance(self.punch_in_date, Unset):
            punch_in_date = UNSET
        elif isinstance(self.punch_in_date, datetime.datetime):
            punch_in_date = self.punch_in_date.isoformat()
        else:
            punch_in_date = self.punch_in_date

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "EmpId": emp_id,
                "PunchTypeId": punch_type_id,
            }
        )
        if labor_item_id is not UNSET:
            field_dict["LaborItemId"] = labor_item_id
        if description is not UNSET:
            field_dict["Description"] = description
        if reason is not UNSET:
            field_dict["Reason"] = reason
        if punch_in_date is not UNSET:
            field_dict["PunchInDate"] = punch_in_date

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        emp_id = d.pop("EmpId")

        punch_type_id = d.pop("PunchTypeId")

        labor_item_id = d.pop("LaborItemId", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("Description", UNSET))

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("Reason", UNSET))

        def _parse_punch_in_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                punch_in_date_type_0 = isoparse(data)

                return punch_in_date_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        punch_in_date = _parse_punch_in_date(d.pop("PunchInDate", UNSET))

        punch_in_request = cls(
            emp_id=emp_id,
            punch_type_id=punch_type_id,
            labor_item_id=labor_item_id,
            description=description,
            reason=reason,
            punch_in_date=punch_in_date,
        )

        return punch_in_request
