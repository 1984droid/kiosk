from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AddExceptionRequest")


@_attrs_define
class AddExceptionRequest:
    brn_id: None | str | Unset = UNSET
    raw_scan: None | str | Unset = UNSET
    bin_id: None | str | Unset = UNSET
    qty: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        raw_scan: None | str | Unset
        if isinstance(self.raw_scan, Unset):
            raw_scan = UNSET
        else:
            raw_scan = self.raw_scan

        bin_id: None | str | Unset
        if isinstance(self.bin_id, Unset):
            bin_id = UNSET
        else:
            bin_id = self.bin_id

        qty = self.qty

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if raw_scan is not UNSET:
            field_dict["RawScan"] = raw_scan
        if bin_id is not UNSET:
            field_dict["BinId"] = bin_id
        if qty is not UNSET:
            field_dict["Qty"] = qty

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

        def _parse_raw_scan(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        raw_scan = _parse_raw_scan(d.pop("RawScan", UNSET))

        def _parse_bin_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bin_id = _parse_bin_id(d.pop("BinId", UNSET))

        qty = d.pop("Qty", UNSET)

        add_exception_request = cls(
            brn_id=brn_id,
            raw_scan=raw_scan,
            bin_id=bin_id,
            qty=qty,
        )

        return add_exception_request
