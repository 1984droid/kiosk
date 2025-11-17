from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateMultipleAmortizationItemRequest")


@_attrs_define
class UpdateMultipleAmortizationItemRequest:
    rcr_id: None | str | Unset = UNSET
    update_mca_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        rcr_id: None | str | Unset
        if isinstance(self.rcr_id, Unset):
            rcr_id = UNSET
        else:
            rcr_id = self.rcr_id

        update_mca_id: None | str | Unset
        if isinstance(self.update_mca_id, Unset):
            update_mca_id = UNSET
        else:
            update_mca_id = self.update_mca_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if rcr_id is not UNSET:
            field_dict["RcrId"] = rcr_id
        if update_mca_id is not UNSET:
            field_dict["UpdateMcaId"] = update_mca_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_rcr_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rcr_id = _parse_rcr_id(d.pop("RcrId", UNSET))

        def _parse_update_mca_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        update_mca_id = _parse_update_mca_id(d.pop("UpdateMcaId", UNSET))

        update_multiple_amortization_item_request = cls(
            rcr_id=rcr_id,
            update_mca_id=update_mca_id,
        )

        return update_multiple_amortization_item_request
