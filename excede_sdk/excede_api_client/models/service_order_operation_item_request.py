from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceOrderOperationItemRequest")


@_attrs_define
class ServiceOrderOperationItemRequest:
    sls_id: None | str | Unset = UNSET
    ops_id: int | Unset = UNSET
    itm_typ: int | Unset = UNSET
    sv_itm: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        sls_id: None | str | Unset
        if isinstance(self.sls_id, Unset):
            sls_id = UNSET
        else:
            sls_id = self.sls_id

        ops_id = self.ops_id

        itm_typ = self.itm_typ

        sv_itm: None | str | Unset
        if isinstance(self.sv_itm, Unset):
            sv_itm = UNSET
        else:
            sv_itm = self.sv_itm

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if sls_id is not UNSET:
            field_dict["SlsId"] = sls_id
        if ops_id is not UNSET:
            field_dict["OpsId"] = ops_id
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if sv_itm is not UNSET:
            field_dict["SvItm"] = sv_itm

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

        ops_id = d.pop("OpsId", UNSET)

        itm_typ = d.pop("ItmTyp", UNSET)

        def _parse_sv_itm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sv_itm = _parse_sv_itm(d.pop("SvItm", UNSET))

        service_order_operation_item_request = cls(
            sls_id=sls_id,
            ops_id=ops_id,
            itm_typ=itm_typ,
            sv_itm=sv_itm,
        )

        return service_order_operation_item_request
