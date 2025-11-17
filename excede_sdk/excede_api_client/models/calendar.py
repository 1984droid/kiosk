from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.calendar_algorithm_type import CalendarAlgorithmType
from ..types import UNSET, Unset

T = TypeVar("T", bound="Calendar")


@_attrs_define
class Calendar:
    min_supported_date_time: datetime.datetime | Unset = UNSET
    max_supported_date_time: datetime.datetime | Unset = UNSET
    algorithm_type: CalendarAlgorithmType | Unset = UNSET
    is_read_only: bool | Unset = UNSET
    eras: list[int] | None | Unset = UNSET
    two_digit_year_max: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        min_supported_date_time: str | Unset = UNSET
        if not isinstance(self.min_supported_date_time, Unset):
            min_supported_date_time = self.min_supported_date_time.isoformat()

        max_supported_date_time: str | Unset = UNSET
        if not isinstance(self.max_supported_date_time, Unset):
            max_supported_date_time = self.max_supported_date_time.isoformat()

        algorithm_type: str | Unset = UNSET
        if not isinstance(self.algorithm_type, Unset):
            algorithm_type = self.algorithm_type.value

        is_read_only = self.is_read_only

        eras: list[int] | None | Unset
        if isinstance(self.eras, Unset):
            eras = UNSET
        elif isinstance(self.eras, list):
            eras = self.eras

        else:
            eras = self.eras

        two_digit_year_max = self.two_digit_year_max

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if min_supported_date_time is not UNSET:
            field_dict["MinSupportedDateTime"] = min_supported_date_time
        if max_supported_date_time is not UNSET:
            field_dict["MaxSupportedDateTime"] = max_supported_date_time
        if algorithm_type is not UNSET:
            field_dict["AlgorithmType"] = algorithm_type
        if is_read_only is not UNSET:
            field_dict["IsReadOnly"] = is_read_only
        if eras is not UNSET:
            field_dict["Eras"] = eras
        if two_digit_year_max is not UNSET:
            field_dict["TwoDigitYearMax"] = two_digit_year_max

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _min_supported_date_time = d.pop("MinSupportedDateTime", UNSET)
        min_supported_date_time: datetime.datetime | Unset
        if isinstance(_min_supported_date_time, Unset):
            min_supported_date_time = UNSET
        else:
            min_supported_date_time = isoparse(_min_supported_date_time)

        _max_supported_date_time = d.pop("MaxSupportedDateTime", UNSET)
        max_supported_date_time: datetime.datetime | Unset
        if isinstance(_max_supported_date_time, Unset):
            max_supported_date_time = UNSET
        else:
            max_supported_date_time = isoparse(_max_supported_date_time)

        _algorithm_type = d.pop("AlgorithmType", UNSET)
        algorithm_type: CalendarAlgorithmType | Unset
        if isinstance(_algorithm_type, Unset):
            algorithm_type = UNSET
        else:
            algorithm_type = CalendarAlgorithmType(_algorithm_type)

        is_read_only = d.pop("IsReadOnly", UNSET)

        def _parse_eras(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                eras_type_0 = cast(list[int], data)

                return eras_type_0
            except:  # noqa: E722
                pass
            return cast(list[int] | None | Unset, data)

        eras = _parse_eras(d.pop("Eras", UNSET))

        two_digit_year_max = d.pop("TwoDigitYearMax", UNSET)

        calendar = cls(
            min_supported_date_time=min_supported_date_time,
            max_supported_date_time=max_supported_date_time,
            algorithm_type=algorithm_type,
            is_read_only=is_read_only,
            eras=eras,
            two_digit_year_max=two_digit_year_max,
        )

        return calendar
