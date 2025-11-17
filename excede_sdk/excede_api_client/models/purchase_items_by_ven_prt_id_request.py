from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PurchaseItemsByVenPrtIdRequest")


@_attrs_define
class PurchaseItemsByVenPrtIdRequest:
    ven_prt_id: None | str | Unset = UNSET
    pkg_slip: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    brn_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        ven_prt_id: None | str | Unset
        if isinstance(self.ven_prt_id, Unset):
            ven_prt_id = UNSET
        else:
            ven_prt_id = self.ven_prt_id

        pkg_slip: None | str | Unset
        if isinstance(self.pkg_slip, Unset):
            pkg_slip = UNSET
        else:
            pkg_slip = self.pkg_slip

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if ven_prt_id is not UNSET:
            field_dict["VenPrtId"] = ven_prt_id
        if pkg_slip is not UNSET:
            field_dict["PkgSlip"] = pkg_slip
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_ven_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_prt_id = _parse_ven_prt_id(d.pop("VenPrtId", UNSET))

        def _parse_pkg_slip(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pkg_slip = _parse_pkg_slip(d.pop("PkgSlip", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        purchase_items_by_ven_prt_id_request = cls(
            ven_prt_id=ven_prt_id,
            pkg_slip=pkg_slip,
            emp_id=emp_id,
            brn_id=brn_id,
        )

        return purchase_items_by_ven_prt_id_request
