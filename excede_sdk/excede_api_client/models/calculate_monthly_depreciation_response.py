from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CalculateMonthlyDepreciationResponse")


@_attrs_define
class CalculateMonthlyDepreciationResponse:
    monthly_depreciation: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        monthly_depreciation = self.monthly_depreciation

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if monthly_depreciation is not UNSET:
            field_dict["MonthlyDepreciation"] = monthly_depreciation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        monthly_depreciation = d.pop("MonthlyDepreciation", UNSET)

        calculate_monthly_depreciation_response = cls(
            monthly_depreciation=monthly_depreciation,
        )

        return calculate_monthly_depreciation_response
