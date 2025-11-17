from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ptsls import PTSLS
    from ..models.ptslsitm_item_list_response import PTSLSITMItemListResponse


T = TypeVar("T", bound="PartOrderListResponse")


@_attrs_define
class PartOrderListResponse:
    ptsls: PTSLS | Unset = UNSET
    ptslsitm_sls: list[PTSLSITMItemListResponse] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        ptsls: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ptsls, Unset):
            ptsls = self.ptsls.to_dict()

        ptslsitm_sls: list[dict[str, Any]] | None | Unset
        if isinstance(self.ptslsitm_sls, Unset):
            ptslsitm_sls = UNSET
        elif isinstance(self.ptslsitm_sls, list):
            ptslsitm_sls = []
            for ptslsitm_sls_type_0_item_data in self.ptslsitm_sls:
                ptslsitm_sls_type_0_item = ptslsitm_sls_type_0_item_data.to_dict()
                ptslsitm_sls.append(ptslsitm_sls_type_0_item)

        else:
            ptslsitm_sls = self.ptslsitm_sls

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if ptsls is not UNSET:
            field_dict["PTSLS"] = ptsls
        if ptslsitm_sls is not UNSET:
            field_dict["PTSLSITM_Sls"] = ptslsitm_sls

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ptsls import PTSLS
        from ..models.ptslsitm_item_list_response import PTSLSITMItemListResponse

        d = dict(src_dict)
        _ptsls = d.pop("PTSLS", UNSET)
        ptsls: PTSLS | Unset
        if isinstance(_ptsls, Unset):
            ptsls = UNSET
        else:
            ptsls = PTSLS.from_dict(_ptsls)

        def _parse_ptslsitm_sls(data: object) -> list[PTSLSITMItemListResponse] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                ptslsitm_sls_type_0 = []
                _ptslsitm_sls_type_0 = data
                for ptslsitm_sls_type_0_item_data in _ptslsitm_sls_type_0:
                    ptslsitm_sls_type_0_item = PTSLSITMItemListResponse.from_dict(ptslsitm_sls_type_0_item_data)

                    ptslsitm_sls_type_0.append(ptslsitm_sls_type_0_item)

                return ptslsitm_sls_type_0
            except:  # noqa: E722
                pass
            return cast(list[PTSLSITMItemListResponse] | None | Unset, data)

        ptslsitm_sls = _parse_ptslsitm_sls(d.pop("PTSLSITM_Sls", UNSET))

        part_order_list_response = cls(
            ptsls=ptsls,
            ptslsitm_sls=ptslsitm_sls,
        )

        return part_order_list_response
