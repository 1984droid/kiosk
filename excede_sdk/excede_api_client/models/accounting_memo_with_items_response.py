from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.acjeitm_item_list_response import ACJEITMItemListResponse
    from ..models.acmem import ACMEM


T = TypeVar("T", bound="AccountingMemoWithItemsResponse")


@_attrs_define
class AccountingMemoWithItemsResponse:
    acmem: ACMEM | Unset = UNSET
    acjeitm_mem: list[ACJEITMItemListResponse] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        acmem: dict[str, Any] | Unset = UNSET
        if not isinstance(self.acmem, Unset):
            acmem = self.acmem.to_dict()

        acjeitm_mem: list[dict[str, Any]] | None | Unset
        if isinstance(self.acjeitm_mem, Unset):
            acjeitm_mem = UNSET
        elif isinstance(self.acjeitm_mem, list):
            acjeitm_mem = []
            for acjeitm_mem_type_0_item_data in self.acjeitm_mem:
                acjeitm_mem_type_0_item = acjeitm_mem_type_0_item_data.to_dict()
                acjeitm_mem.append(acjeitm_mem_type_0_item)

        else:
            acjeitm_mem = self.acjeitm_mem

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if acmem is not UNSET:
            field_dict["ACMEM"] = acmem
        if acjeitm_mem is not UNSET:
            field_dict["ACJEITM_Mem"] = acjeitm_mem

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.acjeitm_item_list_response import ACJEITMItemListResponse
        from ..models.acmem import ACMEM

        d = dict(src_dict)
        _acmem = d.pop("ACMEM", UNSET)
        acmem: ACMEM | Unset
        if isinstance(_acmem, Unset):
            acmem = UNSET
        else:
            acmem = ACMEM.from_dict(_acmem)

        def _parse_acjeitm_mem(data: object) -> list[ACJEITMItemListResponse] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                acjeitm_mem_type_0 = []
                _acjeitm_mem_type_0 = data
                for acjeitm_mem_type_0_item_data in _acjeitm_mem_type_0:
                    acjeitm_mem_type_0_item = ACJEITMItemListResponse.from_dict(acjeitm_mem_type_0_item_data)

                    acjeitm_mem_type_0.append(acjeitm_mem_type_0_item)

                return acjeitm_mem_type_0
            except:  # noqa: E722
                pass
            return cast(list[ACJEITMItemListResponse] | None | Unset, data)

        acjeitm_mem = _parse_acjeitm_mem(d.pop("ACJEITM_Mem", UNSET))

        accounting_memo_with_items_response = cls(
            acmem=acmem,
            acjeitm_mem=acjeitm_mem,
        )

        return accounting_memo_with_items_response
