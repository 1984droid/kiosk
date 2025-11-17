from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="VehicleNotePayoffRequest")


@_attrs_define
class VehicleNotePayoffRequest:
    am_id: int | None | Unset = UNSET
    payoff_date: datetime.datetime | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        am_id: int | None | Unset
        if isinstance(self.am_id, Unset):
            am_id = UNSET
        else:
            am_id = self.am_id

        payoff_date: None | str | Unset
        if isinstance(self.payoff_date, Unset):
            payoff_date = UNSET
        elif isinstance(self.payoff_date, datetime.datetime):
            payoff_date = self.payoff_date.isoformat()
        else:
            payoff_date = self.payoff_date

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if am_id is not UNSET:
            field_dict["AmId"] = am_id
        if payoff_date is not UNSET:
            field_dict["PayoffDate"] = payoff_date

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_am_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        am_id = _parse_am_id(d.pop("AmId", UNSET))

        def _parse_payoff_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                payoff_date_type_0 = isoparse(data)

                return payoff_date_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        payoff_date = _parse_payoff_date(d.pop("PayoffDate", UNSET))

        vehicle_note_payoff_request = cls(
            am_id=am_id,
            payoff_date=payoff_date,
        )

        return vehicle_note_payoff_request
