from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ptpur import PTPUR
    from ..models.ptpuritm_item_list_response import PTPURITMItemListResponse


T = TypeVar("T", bound="PurchaseOrderListResponse")


@_attrs_define
class PurchaseOrderListResponse:
    ptpur: PTPUR | Unset = UNSET
    ptpuritm_pur: list[PTPURITMItemListResponse] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        ptpur: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ptpur, Unset):
            ptpur = self.ptpur.to_dict()

        ptpuritm_pur: list[dict[str, Any]] | None | Unset
        if isinstance(self.ptpuritm_pur, Unset):
            ptpuritm_pur = UNSET
        elif isinstance(self.ptpuritm_pur, list):
            ptpuritm_pur = []
            for ptpuritm_pur_type_0_item_data in self.ptpuritm_pur:
                ptpuritm_pur_type_0_item = ptpuritm_pur_type_0_item_data.to_dict()
                ptpuritm_pur.append(ptpuritm_pur_type_0_item)

        else:
            ptpuritm_pur = self.ptpuritm_pur

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if ptpur is not UNSET:
            field_dict["PTPUR"] = ptpur
        if ptpuritm_pur is not UNSET:
            field_dict["PTPURITM_Pur"] = ptpuritm_pur

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ptpur import PTPUR
        from ..models.ptpuritm_item_list_response import PTPURITMItemListResponse

        d = dict(src_dict)
        _ptpur = d.pop("PTPUR", UNSET)
        ptpur: PTPUR | Unset
        if isinstance(_ptpur, Unset):
            ptpur = UNSET
        else:
            ptpur = PTPUR.from_dict(_ptpur)

        def _parse_ptpuritm_pur(data: object) -> list[PTPURITMItemListResponse] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                ptpuritm_pur_type_0 = []
                _ptpuritm_pur_type_0 = data
                for ptpuritm_pur_type_0_item_data in _ptpuritm_pur_type_0:
                    ptpuritm_pur_type_0_item = PTPURITMItemListResponse.from_dict(ptpuritm_pur_type_0_item_data)

                    ptpuritm_pur_type_0.append(ptpuritm_pur_type_0_item)

                return ptpuritm_pur_type_0
            except:  # noqa: E722
                pass
            return cast(list[PTPURITMItemListResponse] | None | Unset, data)

        ptpuritm_pur = _parse_ptpuritm_pur(d.pop("PTPURITM_Pur", UNSET))

        purchase_order_list_response = cls(
            ptpur=ptpur,
            ptpuritm_pur=ptpuritm_pur,
        )

        return purchase_order_list_response
