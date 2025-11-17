from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.acjeitm_item_list_response import ACJEITMItemListResponse
    from ..models.acrec import ACREC


T = TypeVar("T", bound="AccountingReceiptWithItemsResponse")


@_attrs_define
class AccountingReceiptWithItemsResponse:
    acrec: ACREC | Unset = UNSET
    acjeitm_rec: list[ACJEITMItemListResponse] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        acrec: dict[str, Any] | Unset = UNSET
        if not isinstance(self.acrec, Unset):
            acrec = self.acrec.to_dict()

        acjeitm_rec: list[dict[str, Any]] | None | Unset
        if isinstance(self.acjeitm_rec, Unset):
            acjeitm_rec = UNSET
        elif isinstance(self.acjeitm_rec, list):
            acjeitm_rec = []
            for acjeitm_rec_type_0_item_data in self.acjeitm_rec:
                acjeitm_rec_type_0_item = acjeitm_rec_type_0_item_data.to_dict()
                acjeitm_rec.append(acjeitm_rec_type_0_item)

        else:
            acjeitm_rec = self.acjeitm_rec

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if acrec is not UNSET:
            field_dict["ACREC"] = acrec
        if acjeitm_rec is not UNSET:
            field_dict["ACJEITM_Rec"] = acjeitm_rec

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.acjeitm_item_list_response import ACJEITMItemListResponse
        from ..models.acrec import ACREC

        d = dict(src_dict)
        _acrec = d.pop("ACREC", UNSET)
        acrec: ACREC | Unset
        if isinstance(_acrec, Unset):
            acrec = UNSET
        else:
            acrec = ACREC.from_dict(_acrec)

        def _parse_acjeitm_rec(data: object) -> list[ACJEITMItemListResponse] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                acjeitm_rec_type_0 = []
                _acjeitm_rec_type_0 = data
                for acjeitm_rec_type_0_item_data in _acjeitm_rec_type_0:
                    acjeitm_rec_type_0_item = ACJEITMItemListResponse.from_dict(acjeitm_rec_type_0_item_data)

                    acjeitm_rec_type_0.append(acjeitm_rec_type_0_item)

                return acjeitm_rec_type_0
            except:  # noqa: E722
                pass
            return cast(list[ACJEITMItemListResponse] | None | Unset, data)

        acjeitm_rec = _parse_acjeitm_rec(d.pop("ACJEITM_Rec", UNSET))

        accounting_receipt_with_items_response = cls(
            acrec=acrec,
            acjeitm_rec=acjeitm_rec,
        )

        return accounting_receipt_with_items_response
