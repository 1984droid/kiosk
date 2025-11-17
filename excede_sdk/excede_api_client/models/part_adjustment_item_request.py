from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PartAdjustmentItemRequest")


@_attrs_define
class PartAdjustmentItemRequest:
    adj_id: str
    pt_itm: str

    def to_dict(self) -> dict[str, Any]:
        adj_id = self.adj_id

        pt_itm = self.pt_itm

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "AdjId": adj_id,
                "PtItm": pt_itm,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        adj_id = d.pop("AdjId")

        pt_itm = d.pop("PtItm")

        part_adjustment_item_request = cls(
            adj_id=adj_id,
            pt_itm=pt_itm,
        )

        return part_adjustment_item_request
