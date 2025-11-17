from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSAPIGETWORKROOMANALYTICS")


@_attrs_define
class PSAPIGETWORKROOMANALYTICS:
    work_hrs: float | None | Unset = UNSET
    booked_hrs: float | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        work_hrs: float | None | Unset
        if isinstance(self.work_hrs, Unset):
            work_hrs = UNSET
        else:
            work_hrs = self.work_hrs

        booked_hrs: float | None | Unset
        if isinstance(self.booked_hrs, Unset):
            booked_hrs = UNSET
        else:
            booked_hrs = self.booked_hrs

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if work_hrs is not UNSET:
            field_dict["WorkHrs"] = work_hrs
        if booked_hrs is not UNSET:
            field_dict["BookedHrs"] = booked_hrs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_work_hrs(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        work_hrs = _parse_work_hrs(d.pop("WorkHrs", UNSET))

        def _parse_booked_hrs(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        booked_hrs = _parse_booked_hrs(d.pop("BookedHrs", UNSET))

        psapigetworkroomanalytics = cls(
            work_hrs=work_hrs,
            booked_hrs=booked_hrs,
        )

        return psapigetworkroomanalytics
