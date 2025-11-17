from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateMultiplePartsBinInfoRequest")


@_attrs_define
class UpdateMultiplePartsBinInfoRequest:
    parts_list: list[str] | None | Unset = UNSET
    bin_id_1: None | str | Unset = UNSET
    bin_id_2: None | str | Unset = UNSET
    bin_id_3: None | str | Unset = UNSET
    bin_id_4: None | str | Unset = UNSET
    brn_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        parts_list: list[str] | None | Unset
        if isinstance(self.parts_list, Unset):
            parts_list = UNSET
        elif isinstance(self.parts_list, list):
            parts_list = self.parts_list

        else:
            parts_list = self.parts_list

        bin_id_1: None | str | Unset
        if isinstance(self.bin_id_1, Unset):
            bin_id_1 = UNSET
        else:
            bin_id_1 = self.bin_id_1

        bin_id_2: None | str | Unset
        if isinstance(self.bin_id_2, Unset):
            bin_id_2 = UNSET
        else:
            bin_id_2 = self.bin_id_2

        bin_id_3: None | str | Unset
        if isinstance(self.bin_id_3, Unset):
            bin_id_3 = UNSET
        else:
            bin_id_3 = self.bin_id_3

        bin_id_4: None | str | Unset
        if isinstance(self.bin_id_4, Unset):
            bin_id_4 = UNSET
        else:
            bin_id_4 = self.bin_id_4

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if parts_list is not UNSET:
            field_dict["PartsList"] = parts_list
        if bin_id_1 is not UNSET:
            field_dict["BinId1"] = bin_id_1
        if bin_id_2 is not UNSET:
            field_dict["BinId2"] = bin_id_2
        if bin_id_3 is not UNSET:
            field_dict["BinId3"] = bin_id_3
        if bin_id_4 is not UNSET:
            field_dict["BinId4"] = bin_id_4
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_parts_list(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                parts_list_type_0 = cast(list[str], data)

                return parts_list_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        parts_list = _parse_parts_list(d.pop("PartsList", UNSET))

        def _parse_bin_id_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bin_id_1 = _parse_bin_id_1(d.pop("BinId1", UNSET))

        def _parse_bin_id_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bin_id_2 = _parse_bin_id_2(d.pop("BinId2", UNSET))

        def _parse_bin_id_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bin_id_3 = _parse_bin_id_3(d.pop("BinId3", UNSET))

        def _parse_bin_id_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bin_id_4 = _parse_bin_id_4(d.pop("BinId4", UNSET))

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        update_multiple_parts_bin_info_request = cls(
            parts_list=parts_list,
            bin_id_1=bin_id_1,
            bin_id_2=bin_id_2,
            bin_id_3=bin_id_3,
            bin_id_4=bin_id_4,
            brn_id=brn_id,
        )

        return update_multiple_parts_bin_info_request
