from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessScanRequest")


@_attrs_define
class ProcessScanRequest:
    brn_id: None | str | Unset = UNSET
    bin_id: None | str | Unset = UNSET
    ven_prt_id: None | str | Unset = UNSET
    qty: float | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    write_in: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        bin_id: None | str | Unset
        if isinstance(self.bin_id, Unset):
            bin_id = UNSET
        else:
            bin_id = self.bin_id

        ven_prt_id: None | str | Unset
        if isinstance(self.ven_prt_id, Unset):
            ven_prt_id = UNSET
        else:
            ven_prt_id = self.ven_prt_id

        qty = self.qty

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        write_in = self.write_in

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if bin_id is not UNSET:
            field_dict["BinId"] = bin_id
        if ven_prt_id is not UNSET:
            field_dict["VenPrtId"] = ven_prt_id
        if qty is not UNSET:
            field_dict["Qty"] = qty
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if write_in is not UNSET:
            field_dict["WriteIn"] = write_in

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

        def _parse_bin_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bin_id = _parse_bin_id(d.pop("BinId", UNSET))

        def _parse_ven_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_prt_id = _parse_ven_prt_id(d.pop("VenPrtId", UNSET))

        qty = d.pop("Qty", UNSET)

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        write_in = d.pop("WriteIn", UNSET)

        process_scan_request = cls(
            brn_id=brn_id,
            bin_id=bin_id,
            ven_prt_id=ven_prt_id,
            qty=qty,
            emp_id=emp_id,
            write_in=write_in,
        )

        return process_scan_request
