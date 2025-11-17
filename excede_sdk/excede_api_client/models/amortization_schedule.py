from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AmortizationSchedule")


@_attrs_define
class AmortizationSchedule:
    description: None | str | Unset = UNSET
    amount: float | Unset = UNSET
    date_expensed: None | str | Unset = UNSET
    date_created: None | str | Unset = UNSET
    months_left: int | None | Unset = UNSET
    je_id: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        amount = self.amount

        date_expensed: None | str | Unset
        if isinstance(self.date_expensed, Unset):
            date_expensed = UNSET
        else:
            date_expensed = self.date_expensed

        date_created: None | str | Unset
        if isinstance(self.date_created, Unset):
            date_created = UNSET
        else:
            date_created = self.date_created

        months_left: int | None | Unset
        if isinstance(self.months_left, Unset):
            months_left = UNSET
        else:
            months_left = self.months_left

        je_id: int | None | Unset
        if isinstance(self.je_id, Unset):
            je_id = UNSET
        else:
            je_id = self.je_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if description is not UNSET:
            field_dict["Description"] = description
        if amount is not UNSET:
            field_dict["Amount"] = amount
        if date_expensed is not UNSET:
            field_dict["DateExpensed"] = date_expensed
        if date_created is not UNSET:
            field_dict["DateCreated"] = date_created
        if months_left is not UNSET:
            field_dict["MonthsLeft"] = months_left
        if je_id is not UNSET:
            field_dict["JeId"] = je_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("Description", UNSET))

        amount = d.pop("Amount", UNSET)

        def _parse_date_expensed(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        date_expensed = _parse_date_expensed(d.pop("DateExpensed", UNSET))

        def _parse_date_created(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        date_created = _parse_date_created(d.pop("DateCreated", UNSET))

        def _parse_months_left(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        months_left = _parse_months_left(d.pop("MonthsLeft", UNSET))

        def _parse_je_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        je_id = _parse_je_id(d.pop("JeId", UNSET))

        amortization_schedule = cls(
            description=description,
            amount=amount,
            date_expensed=date_expensed,
            date_created=date_created,
            months_left=months_left,
            je_id=je_id,
        )

        return amortization_schedule
