from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSPRODUCTWORKSPACEFEATURE")


@_attrs_define
class PSPRODUCTWORKSPACEFEATURE:
    id: int | Unset = UNSET
    wsp_id: int | Unset = UNSET
    product_id: int | Unset = UNSET
    feature_id: int | Unset = UNSET
    access_level: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        wsp_id = self.wsp_id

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
        if wsp_id is not UNSET:
            field_dict["WspId"] = wsp_id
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

        wsp_id = d.pop("WspId", UNSET)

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

        psproductworkspacefeature = cls(
            id=id,
            wsp_id=wsp_id,
            product_id=product_id,
            feature_id=feature_id,
            access_level=access_level,
            ts=ts,
        )

        return psproductworkspacefeature
