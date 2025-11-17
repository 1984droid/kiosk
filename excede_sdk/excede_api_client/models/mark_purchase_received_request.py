from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="MarkPurchaseReceivedRequest")


@_attrs_define
class MarkPurchaseReceivedRequest:
    pur_id: None | str | Unset = UNSET
    pkg_slip: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        pur_id: None | str | Unset
        if isinstance(self.pur_id, Unset):
            pur_id = UNSET
        else:
            pur_id = self.pur_id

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

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if pur_id is not UNSET:
            field_dict["PurId"] = pur_id
        if pkg_slip is not UNSET:
            field_dict["PkgSlip"] = pkg_slip
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_pur_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pur_id = _parse_pur_id(d.pop("PurId", UNSET))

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

        mark_purchase_received_request = cls(
            pur_id=pur_id,
            pkg_slip=pkg_slip,
            emp_id=emp_id,
        )

        return mark_purchase_received_request
