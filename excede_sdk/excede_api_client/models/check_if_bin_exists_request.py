from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CheckIfBinExistsRequest")


@_attrs_define
class CheckIfBinExistsRequest:
    bin_id: None | str | Unset = UNSET
    brn_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        bin_id: None | str | Unset
        if isinstance(self.bin_id, Unset):
            bin_id = UNSET
        else:
            bin_id = self.bin_id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if bin_id is not UNSET:
            field_dict["BinId"] = bin_id
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_bin_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bin_id = _parse_bin_id(d.pop("BinId", UNSET))

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        check_if_bin_exists_request = cls(
            bin_id=bin_id,
            brn_id=brn_id,
        )

        return check_if_bin_exists_request
