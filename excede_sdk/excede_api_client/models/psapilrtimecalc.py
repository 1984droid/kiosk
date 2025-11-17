from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSAPILRTIMECALC")


@_attrs_define
class PSAPILRTIMECALC:
    months: int | Unset = UNSET
    weeks: int | Unset = UNSET
    days: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        months = self.months

        weeks = self.weeks

        days = self.days

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if months is not UNSET:
            field_dict["Months"] = months
        if weeks is not UNSET:
            field_dict["Weeks"] = weeks
        if days is not UNSET:
            field_dict["Days"] = days

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        months = d.pop("Months", UNSET)

        weeks = d.pop("Weeks", UNSET)

        days = d.pop("Days", UNSET)

        psapilrtimecalc = cls(
            months=months,
            weeks=weeks,
            days=days,
        )

        return psapilrtimecalc
