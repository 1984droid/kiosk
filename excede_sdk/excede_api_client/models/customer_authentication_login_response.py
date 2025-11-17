from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CustomerAuthenticationLoginResponse")


@_attrs_define
class CustomerAuthenticationLoginResponse:
    authenticated: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        authenticated = self.authenticated

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if authenticated is not UNSET:
            field_dict["Authenticated"] = authenticated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        authenticated = d.pop("Authenticated", UNSET)

        customer_authentication_login_response = cls(
            authenticated=authenticated,
        )

        return customer_authentication_login_response
