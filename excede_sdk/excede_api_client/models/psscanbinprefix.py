from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSSCANBINPREFIX")


@_attrs_define
class PSSCANBINPREFIX:
    id: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    bin_prefix: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        bin_prefix: None | str | Unset
        if isinstance(self.bin_prefix, Unset):
            bin_prefix = UNSET
        else:
            bin_prefix = self.bin_prefix

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if bin_prefix is not UNSET:
            field_dict["BinPrefix"] = bin_prefix

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_bin_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bin_prefix = _parse_bin_prefix(d.pop("BinPrefix", UNSET))

        psscanbinprefix = cls(
            id=id,
            brn_id=brn_id,
            bin_prefix=bin_prefix,
        )

        return psscanbinprefix
