from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.acdsb import ACDSB
    from ..models.acjeitm_item_list_response import ACJEITMItemListResponse


T = TypeVar("T", bound="AccountingDisbursementWithItemsResponse")


@_attrs_define
class AccountingDisbursementWithItemsResponse:
    acdsb: ACDSB | Unset = UNSET
    acjeitm_dsb: list[ACJEITMItemListResponse] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        acdsb: dict[str, Any] | Unset = UNSET
        if not isinstance(self.acdsb, Unset):
            acdsb = self.acdsb.to_dict()

        acjeitm_dsb: list[dict[str, Any]] | None | Unset
        if isinstance(self.acjeitm_dsb, Unset):
            acjeitm_dsb = UNSET
        elif isinstance(self.acjeitm_dsb, list):
            acjeitm_dsb = []
            for acjeitm_dsb_type_0_item_data in self.acjeitm_dsb:
                acjeitm_dsb_type_0_item = acjeitm_dsb_type_0_item_data.to_dict()
                acjeitm_dsb.append(acjeitm_dsb_type_0_item)

        else:
            acjeitm_dsb = self.acjeitm_dsb

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if acdsb is not UNSET:
            field_dict["ACDSB"] = acdsb
        if acjeitm_dsb is not UNSET:
            field_dict["ACJEITM_Dsb"] = acjeitm_dsb

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.acdsb import ACDSB
        from ..models.acjeitm_item_list_response import ACJEITMItemListResponse

        d = dict(src_dict)
        _acdsb = d.pop("ACDSB", UNSET)
        acdsb: ACDSB | Unset
        if isinstance(_acdsb, Unset):
            acdsb = UNSET
        else:
            acdsb = ACDSB.from_dict(_acdsb)

        def _parse_acjeitm_dsb(data: object) -> list[ACJEITMItemListResponse] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                acjeitm_dsb_type_0 = []
                _acjeitm_dsb_type_0 = data
                for acjeitm_dsb_type_0_item_data in _acjeitm_dsb_type_0:
                    acjeitm_dsb_type_0_item = ACJEITMItemListResponse.from_dict(acjeitm_dsb_type_0_item_data)

                    acjeitm_dsb_type_0.append(acjeitm_dsb_type_0_item)

                return acjeitm_dsb_type_0
            except:  # noqa: E722
                pass
            return cast(list[ACJEITMItemListResponse] | None | Unset, data)

        acjeitm_dsb = _parse_acjeitm_dsb(d.pop("ACJEITM_Dsb", UNSET))

        accounting_disbursement_with_items_response = cls(
            acdsb=acdsb,
            acjeitm_dsb=acjeitm_dsb,
        )

        return accounting_disbursement_with_items_response
