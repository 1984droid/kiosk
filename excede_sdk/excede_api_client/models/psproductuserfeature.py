from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSPRODUCTUSERFEATURE")


@_attrs_define
class PSPRODUCTUSERFEATURE:
    id: int | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    product_id: int | Unset = UNSET
    feature_id: int | Unset = UNSET
    access_level: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        product_id = self.product_id

        feature_id = self.feature_id

        access_level = self.access_level

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if product_id is not UNSET:
            field_dict["ProductId"] = product_id
        if feature_id is not UNSET:
            field_dict["FeatureId"] = feature_id
        if access_level is not UNSET:
            field_dict["AccessLevel"] = access_level
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        product_id = d.pop("ProductId", UNSET)

        feature_id = d.pop("FeatureId", UNSET)

        access_level = d.pop("AccessLevel", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        psproductuserfeature = cls(
            id=id,
            emp_id=emp_id,
            product_id=product_id,
            feature_id=feature_id,
            access_level=access_level,
            ts=ts,
        )

        return psproductuserfeature
