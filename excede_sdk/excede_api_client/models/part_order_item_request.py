from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PartOrderItemRequest")


@_attrs_define
class PartOrderItemRequest:
    sls_id: None | str | Unset = UNSET
    pt_itm: None | str | Unset = UNSET
    itm_typ: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        sls_id: None | str | Unset
        if isinstance(self.sls_id, Unset):
            sls_id = UNSET
        else:
            sls_id = self.sls_id

        pt_itm: None | str | Unset
        if isinstance(self.pt_itm, Unset):
            pt_itm = UNSET
        else:
            pt_itm = self.pt_itm

        itm_typ = self.itm_typ

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if sls_id is not UNSET:
            field_dict["SlsId"] = sls_id
        if pt_itm is not UNSET:
            field_dict["PtItm"] = pt_itm
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_sls_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_id = _parse_sls_id(d.pop("SlsId", UNSET))

        def _parse_pt_itm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pt_itm = _parse_pt_itm(d.pop("PtItm", UNSET))

        itm_typ = d.pop("ItmTyp", UNSET)

        part_order_item_request = cls(
            sls_id=sls_id,
            pt_itm=pt_itm,
            itm_typ=itm_typ,
        )

        return part_order_item_request
