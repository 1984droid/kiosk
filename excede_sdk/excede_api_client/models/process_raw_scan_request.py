from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessRawScanRequest")


@_attrs_define
class ProcessRawScanRequest:
    brn_id: None | str | Unset = UNSET
    app_id: int | Unset = UNSET
    bin_mode: bool | Unset = UNSET
    raw_data: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        app_id = self.app_id

        bin_mode = self.bin_mode

        raw_data: None | str | Unset
        if isinstance(self.raw_data, Unset):
            raw_data = UNSET
        else:
            raw_data = self.raw_data

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if app_id is not UNSET:
            field_dict["AppId"] = app_id
        if bin_mode is not UNSET:
            field_dict["BinMode"] = bin_mode
        if raw_data is not UNSET:
            field_dict["RawData"] = raw_data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        app_id = d.pop("AppId", UNSET)

        bin_mode = d.pop("BinMode", UNSET)

        def _parse_raw_data(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        raw_data = _parse_raw_data(d.pop("RawData", UNSET))

        process_raw_scan_request = cls(
            brn_id=brn_id,
            app_id=app_id,
            bin_mode=bin_mode,
            raw_data=raw_data,
        )

        return process_raw_scan_request
