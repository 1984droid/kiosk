from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AuthenticationLoginResponse")


@_attrs_define
class AuthenticationLoginResponse:
    authenticated: bool | Unset = UNSET
    default_brn_id: None | str | Unset = UNSET
    default_branch_name: None | str | Unset = UNSET
    azure_ad_auth_required: bool | Unset = UNSET
    azure_ad_client_id: None | str | Unset = UNSET
    azure_ad_tenant_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        authenticated = self.authenticated

        default_brn_id: None | str | Unset
        if isinstance(self.default_brn_id, Unset):
            default_brn_id = UNSET
        else:
            default_brn_id = self.default_brn_id

        default_branch_name: None | str | Unset
        if isinstance(self.default_branch_name, Unset):
            default_branch_name = UNSET
        else:
            default_branch_name = self.default_branch_name

        azure_ad_auth_required = self.azure_ad_auth_required

        azure_ad_client_id: None | str | Unset
        if isinstance(self.azure_ad_client_id, Unset):
            azure_ad_client_id = UNSET
        else:
            azure_ad_client_id = self.azure_ad_client_id

        azure_ad_tenant_id: None | str | Unset
        if isinstance(self.azure_ad_tenant_id, Unset):
            azure_ad_tenant_id = UNSET
        else:
            azure_ad_tenant_id = self.azure_ad_tenant_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if authenticated is not UNSET:
            field_dict["Authenticated"] = authenticated
        if default_brn_id is not UNSET:
            field_dict["DefaultBrnId"] = default_brn_id
        if default_branch_name is not UNSET:
            field_dict["DefaultBranchName"] = default_branch_name
        if azure_ad_auth_required is not UNSET:
            field_dict["AzureAdAuthRequired"] = azure_ad_auth_required
        if azure_ad_client_id is not UNSET:
            field_dict["AzureAdClientId"] = azure_ad_client_id
        if azure_ad_tenant_id is not UNSET:
            field_dict["AzureAdTenantId"] = azure_ad_tenant_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        authenticated = d.pop("Authenticated", UNSET)

        def _parse_default_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_brn_id = _parse_default_brn_id(d.pop("DefaultBrnId", UNSET))

        def _parse_default_branch_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_branch_name = _parse_default_branch_name(d.pop("DefaultBranchName", UNSET))

        azure_ad_auth_required = d.pop("AzureAdAuthRequired", UNSET)

        def _parse_azure_ad_client_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        azure_ad_client_id = _parse_azure_ad_client_id(d.pop("AzureAdClientId", UNSET))

        def _parse_azure_ad_tenant_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        azure_ad_tenant_id = _parse_azure_ad_tenant_id(d.pop("AzureAdTenantId", UNSET))

        authentication_login_response = cls(
            authenticated=authenticated,
            default_brn_id=default_brn_id,
            default_branch_name=default_branch_name,
            azure_ad_auth_required=azure_ad_auth_required,
            azure_ad_client_id=azure_ad_client_id,
            azure_ad_tenant_id=azure_ad_tenant_id,
        )

        return authentication_login_response
