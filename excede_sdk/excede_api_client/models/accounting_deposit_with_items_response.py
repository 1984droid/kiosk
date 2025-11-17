from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.acdep import ACDEP
    from ..models.acjeitm_item_list_response import ACJEITMItemListResponse


T = TypeVar("T", bound="AccountingDepositWithItemsResponse")


@_attrs_define
class AccountingDepositWithItemsResponse:
    acdep: ACDEP | Unset = UNSET
    acjeitm_dep: list[ACJEITMItemListResponse] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        acdep: dict[str, Any] | Unset = UNSET
        if not isinstance(self.acdep, Unset):
            acdep = self.acdep.to_dict()

        acjeitm_dep: list[dict[str, Any]] | None | Unset
        if isinstance(self.acjeitm_dep, Unset):
            acjeitm_dep = UNSET
        elif isinstance(self.acjeitm_dep, list):
            acjeitm_dep = []
            for acjeitm_dep_type_0_item_data in self.acjeitm_dep:
                acjeitm_dep_type_0_item = acjeitm_dep_type_0_item_data.to_dict()
                acjeitm_dep.append(acjeitm_dep_type_0_item)

        else:
            acjeitm_dep = self.acjeitm_dep

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if acdep is not UNSET:
            field_dict["ACDEP"] = acdep
        if acjeitm_dep is not UNSET:
            field_dict["ACJEITM_Dep"] = acjeitm_dep

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.acdep import ACDEP
        from ..models.acjeitm_item_list_response import ACJEITMItemListResponse

        d = dict(src_dict)
        _acdep = d.pop("ACDEP", UNSET)
        acdep: ACDEP | Unset
        if isinstance(_acdep, Unset):
            acdep = UNSET
        else:
            acdep = ACDEP.from_dict(_acdep)

        def _parse_acjeitm_dep(data: object) -> list[ACJEITMItemListResponse] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                acjeitm_dep_type_0 = []
                _acjeitm_dep_type_0 = data
                for acjeitm_dep_type_0_item_data in _acjeitm_dep_type_0:
                    acjeitm_dep_type_0_item = ACJEITMItemListResponse.from_dict(acjeitm_dep_type_0_item_data)

                    acjeitm_dep_type_0.append(acjeitm_dep_type_0_item)

                return acjeitm_dep_type_0
            except:  # noqa: E722
                pass
            return cast(list[ACJEITMItemListResponse] | None | Unset, data)

        acjeitm_dep = _parse_acjeitm_dep(d.pop("ACJEITM_Dep", UNSET))

        accounting_deposit_with_items_response = cls(
            acdep=acdep,
            acjeitm_dep=acjeitm_dep,
        )

        return accounting_deposit_with_items_response
