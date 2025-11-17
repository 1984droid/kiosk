from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PunchOutRequest")


@_attrs_define
class PunchOutRequest:
    emp_id: str
    punch_type_id: int
    """ 362 = Attendance, 363 = Break-Time, 364 = Other, 365 = Shop-Floor (Job) """
    reason: None | str | Unset = UNSET
    punch_out_date: datetime.datetime | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        emp_id = self.emp_id

        punch_type_id = self.punch_type_id

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        punch_out_date: None | str | Unset
        if isinstance(self.punch_out_date, Unset):
            punch_out_date = UNSET
        elif isinstance(self.punch_out_date, datetime.datetime):
            punch_out_date = self.punch_out_date.isoformat()
        else:
            punch_out_date = self.punch_out_date

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "EmpId": emp_id,
                "PunchTypeId": punch_type_id,
            }
        )
        if reason is not UNSET:
            field_dict["Reason"] = reason
        if punch_out_date is not UNSET:
            field_dict["PunchOutDate"] = punch_out_date

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        emp_id = d.pop("EmpId")

        punch_type_id = d.pop("PunchTypeId")

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("Reason", UNSET))

        def _parse_punch_out_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                punch_out_date_type_0 = isoparse(data)

                return punch_out_date_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        punch_out_date = _parse_punch_out_date(d.pop("PunchOutDate", UNSET))

        punch_out_request = cls(
            emp_id=emp_id,
            punch_type_id=punch_type_id,
            reason=reason,
            punch_out_date=punch_out_date,
        )

        return punch_out_request
