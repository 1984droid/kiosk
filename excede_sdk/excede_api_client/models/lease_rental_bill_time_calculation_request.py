from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="LeaseRentalBillTimeCalculationRequest")


@_attrs_define
class LeaseRentalBillTimeCalculationRequest:
    date_begin: datetime.datetime | None | Unset = UNSET
    date_end: datetime.datetime | None | Unset = UNSET
    five_day_week: bool | None | Unset = UNSET
    days_to_week: int | None | Unset = UNSET
    weeks_to_month: int | None | Unset = UNSET
    grace_hours: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        date_begin: None | str | Unset
        if isinstance(self.date_begin, Unset):
            date_begin = UNSET
        elif isinstance(self.date_begin, datetime.datetime):
            date_begin = self.date_begin.isoformat()
        else:
            date_begin = self.date_begin

        date_end: None | str | Unset
        if isinstance(self.date_end, Unset):
            date_end = UNSET
        elif isinstance(self.date_end, datetime.datetime):
            date_end = self.date_end.isoformat()
        else:
            date_end = self.date_end

        five_day_week: bool | None | Unset
        if isinstance(self.five_day_week, Unset):
            five_day_week = UNSET
        else:
            five_day_week = self.five_day_week

        days_to_week: int | None | Unset
        if isinstance(self.days_to_week, Unset):
            days_to_week = UNSET
        else:
            days_to_week = self.days_to_week

        weeks_to_month: int | None | Unset
        if isinstance(self.weeks_to_month, Unset):
            weeks_to_month = UNSET
        else:
            weeks_to_month = self.weeks_to_month

        grace_hours: int | None | Unset
        if isinstance(self.grace_hours, Unset):
            grace_hours = UNSET
        else:
            grace_hours = self.grace_hours

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if date_begin is not UNSET:
            field_dict["DateBegin"] = date_begin
        if date_end is not UNSET:
            field_dict["DateEnd"] = date_end
        if five_day_week is not UNSET:
            field_dict["FiveDayWeek"] = five_day_week
        if days_to_week is not UNSET:
            field_dict["DaysToWeek"] = days_to_week
        if weeks_to_month is not UNSET:
            field_dict["WeeksToMonth"] = weeks_to_month
        if grace_hours is not UNSET:
            field_dict["GraceHours"] = grace_hours

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_date_begin(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_begin_type_0 = isoparse(data)

                return date_begin_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_begin = _parse_date_begin(d.pop("DateBegin", UNSET))

        def _parse_date_end(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_end_type_0 = isoparse(data)

                return date_end_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_end = _parse_date_end(d.pop("DateEnd", UNSET))

        def _parse_five_day_week(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        five_day_week = _parse_five_day_week(d.pop("FiveDayWeek", UNSET))

        def _parse_days_to_week(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        days_to_week = _parse_days_to_week(d.pop("DaysToWeek", UNSET))

        def _parse_weeks_to_month(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        weeks_to_month = _parse_weeks_to_month(d.pop("WeeksToMonth", UNSET))

        def _parse_grace_hours(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        grace_hours = _parse_grace_hours(d.pop("GraceHours", UNSET))

        lease_rental_bill_time_calculation_request = cls(
            date_begin=date_begin,
            date_end=date_end,
            five_day_week=five_day_week,
            days_to_week=days_to_week,
            weeks_to_month=weeks_to_month,
            grace_hours=grace_hours,
        )

        return lease_rental_bill_time_calculation_request
