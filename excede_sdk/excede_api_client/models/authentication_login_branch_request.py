from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AuthenticationLoginBranchRequest")


@_attrs_define
class AuthenticationLoginBranchRequest:
    emp_id: None | str | Unset = UNSET
    password: None | str | Unset = UNSET
    brn_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        password: None | str | Unset
        if isinstance(self.password, Unset):
            password = UNSET
        else:
            password = self.password

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if password is not UNSET:
            field_dict["Password"] = password
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_password(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        password = _parse_password(d.pop("Password", UNSET))

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        authentication_login_branch_request = cls(
            emp_id=emp_id,
            password=password,
            brn_id=brn_id,
        )

        return authentication_login_branch_request
