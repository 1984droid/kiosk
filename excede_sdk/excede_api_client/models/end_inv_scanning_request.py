from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="EndInvScanningRequest")


@_attrs_define
class EndInvScanningRequest:
    brn_id: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    pwd: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        pwd: None | str | Unset
        if isinstance(self.pwd, Unset):
            pwd = UNSET
        else:
            pwd = self.pwd

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if pwd is not UNSET:
            field_dict["Pwd"] = pwd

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

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_pwd(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pwd = _parse_pwd(d.pop("Pwd", UNSET))

        end_inv_scanning_request = cls(
            brn_id=brn_id,
            emp_id=emp_id,
            pwd=pwd,
        )

        return end_inv_scanning_request
