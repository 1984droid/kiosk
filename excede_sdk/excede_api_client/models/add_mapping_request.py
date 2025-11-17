from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AddMappingRequest")


@_attrs_define
class AddMappingRequest:
    brn_id: None | str | Unset = UNSET
    raw_scan: None | str | Unset = UNSET
    ven_prt_id: None | str | Unset = UNSET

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

        ven_prt_id: None | str | Unset
        if isinstance(self.ven_prt_id, Unset):
            ven_prt_id = UNSET
        else:
            ven_prt_id = self.ven_prt_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if raw_scan is not UNSET:
            field_dict["RawScan"] = raw_scan
        if ven_prt_id is not UNSET:
            field_dict["VenPrtId"] = ven_prt_id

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

        def _parse_ven_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_prt_id = _parse_ven_prt_id(d.pop("VenPrtId", UNSET))

        add_mapping_request = cls(
            brn_id=brn_id,
            raw_scan=raw_scan,
            ven_prt_id=ven_prt_id,
        )

        return add_mapping_request
