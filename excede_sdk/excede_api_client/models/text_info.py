from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="TextInfo")


@_attrs_define
class TextInfo:
    ansi_code_page: int | Unset = UNSET
    oem_code_page: int | Unset = UNSET
    mac_code_page: int | Unset = UNSET
    ebcdic_code_page: int | Unset = UNSET
    lcid: int | Unset = UNSET
    culture_name: None | str | Unset = UNSET
    is_read_only: bool | Unset = UNSET
    list_separator: None | str | Unset = UNSET
    is_right_to_left: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        ansi_code_page = self.ansi_code_page

        oem_code_page = self.oem_code_page

        mac_code_page = self.mac_code_page

        ebcdic_code_page = self.ebcdic_code_page

        lcid = self.lcid

        culture_name: None | str | Unset
        if isinstance(self.culture_name, Unset):
            culture_name = UNSET
        else:
            culture_name = self.culture_name

        is_read_only = self.is_read_only

        list_separator: None | str | Unset
        if isinstance(self.list_separator, Unset):
            list_separator = UNSET
        else:
            list_separator = self.list_separator

        is_right_to_left = self.is_right_to_left

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if ansi_code_page is not UNSET:
            field_dict["ANSICodePage"] = ansi_code_page
        if oem_code_page is not UNSET:
            field_dict["OEMCodePage"] = oem_code_page
        if mac_code_page is not UNSET:
            field_dict["MacCodePage"] = mac_code_page
        if ebcdic_code_page is not UNSET:
            field_dict["EBCDICCodePage"] = ebcdic_code_page
        if lcid is not UNSET:
            field_dict["LCID"] = lcid
        if culture_name is not UNSET:
            field_dict["CultureName"] = culture_name
        if is_read_only is not UNSET:
            field_dict["IsReadOnly"] = is_read_only
        if list_separator is not UNSET:
            field_dict["ListSeparator"] = list_separator
        if is_right_to_left is not UNSET:
            field_dict["IsRightToLeft"] = is_right_to_left

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ansi_code_page = d.pop("ANSICodePage", UNSET)

        oem_code_page = d.pop("OEMCodePage", UNSET)

        mac_code_page = d.pop("MacCodePage", UNSET)

        ebcdic_code_page = d.pop("EBCDICCodePage", UNSET)

        lcid = d.pop("LCID", UNSET)

        def _parse_culture_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        culture_name = _parse_culture_name(d.pop("CultureName", UNSET))

        is_read_only = d.pop("IsReadOnly", UNSET)

        def _parse_list_separator(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        list_separator = _parse_list_separator(d.pop("ListSeparator", UNSET))

        is_right_to_left = d.pop("IsRightToLeft", UNSET)

        text_info = cls(
            ansi_code_page=ansi_code_page,
            oem_code_page=oem_code_page,
            mac_code_page=mac_code_page,
            ebcdic_code_page=ebcdic_code_page,
            lcid=lcid,
            culture_name=culture_name,
            is_read_only=is_read_only,
            list_separator=list_separator,
            is_right_to_left=is_right_to_left,
        )

        return text_info
