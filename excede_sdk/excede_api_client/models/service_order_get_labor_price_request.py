from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceOrderGetLaborPriceRequest")


@_attrs_define
class ServiceOrderGetLaborPriceRequest:
    cus_id: None | str | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    lbr_id: None | str | Unset = UNSET
    sls_typ_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        lbr_id: None | str | Unset
        if isinstance(self.lbr_id, Unset):
            lbr_id = UNSET
        else:
            lbr_id = self.lbr_id

        sls_typ_id: None | str | Unset
        if isinstance(self.sls_typ_id, Unset):
            sls_typ_id = UNSET
        else:
            sls_typ_id = self.sls_typ_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if lbr_id is not UNSET:
            field_dict["LbrId"] = lbr_id
        if sls_typ_id is not UNSET:
            field_dict["SlsTypId"] = sls_typ_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_lbr_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lbr_id = _parse_lbr_id(d.pop("LbrId", UNSET))

        def _parse_sls_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_typ_id = _parse_sls_typ_id(d.pop("SlsTypId", UNSET))

        service_order_get_labor_price_request = cls(
            cus_id=cus_id,
            brn_id=brn_id,
            lbr_id=lbr_id,
            sls_typ_id=sls_typ_id,
        )

        return service_order_get_labor_price_request
