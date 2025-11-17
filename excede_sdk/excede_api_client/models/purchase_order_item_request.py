from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PurchaseOrderItemRequest")


@_attrs_define
class PurchaseOrderItemRequest:
    pur_id: str
    pt_itm: str
    itm_typ: int

    def to_dict(self) -> dict[str, Any]:
        pur_id = self.pur_id

        pt_itm = self.pt_itm

        itm_typ = self.itm_typ

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "PurId": pur_id,
                "PtItm": pt_itm,
                "ItmTyp": itm_typ,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pur_id = d.pop("PurId")

        pt_itm = d.pop("PtItm")

        itm_typ = d.pop("ItmTyp")

        purchase_order_item_request = cls(
            pur_id=pur_id,
            pt_itm=pt_itm,
            itm_typ=itm_typ,
        )

        return purchase_order_item_request
