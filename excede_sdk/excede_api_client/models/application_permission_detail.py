from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.permission_detail import PermissionDetail


T = TypeVar("T", bound="ApplicationPermissionDetail")


@_attrs_define
class ApplicationPermissionDetail:
    emp_id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    role: None | str | Unset = UNSET
    type_: None | str | Unset = UNSET
    workspace: None | str | Unset = UNSET
    permissions: int | Unset = UNSET
    has_existing_permissions: bool | Unset = UNSET
    permission_detail: PermissionDetail | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        role: None | str | Unset
        if isinstance(self.role, Unset):
            role = UNSET
        else:
            role = self.role

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        workspace: None | str | Unset
        if isinstance(self.workspace, Unset):
            workspace = UNSET
        else:
            workspace = self.workspace

        permissions = self.permissions

        has_existing_permissions = self.has_existing_permissions

        permission_detail: dict[str, Any] | Unset = UNSET
        if not isinstance(self.permission_detail, Unset):
            permission_detail = self.permission_detail.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if name is not UNSET:
            field_dict["Name"] = name
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if role is not UNSET:
            field_dict["Role"] = role
        if type_ is not UNSET:
            field_dict["Type"] = type_
        if workspace is not UNSET:
            field_dict["Workspace"] = workspace
        if permissions is not UNSET:
            field_dict["Permissions"] = permissions
        if has_existing_permissions is not UNSET:
            field_dict["HasExistingPermissions"] = has_existing_permissions
        if permission_detail is not UNSET:
            field_dict["PermissionDetail"] = permission_detail

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.permission_detail import PermissionDetail

        d = dict(src_dict)

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        role = _parse_role(d.pop("Role", UNSET))

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("Type", UNSET))

        def _parse_workspace(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        workspace = _parse_workspace(d.pop("Workspace", UNSET))

        permissions = d.pop("Permissions", UNSET)

        has_existing_permissions = d.pop("HasExistingPermissions", UNSET)

        _permission_detail = d.pop("PermissionDetail", UNSET)
        permission_detail: PermissionDetail | Unset
        if isinstance(_permission_detail, Unset):
            permission_detail = UNSET
        else:
            permission_detail = PermissionDetail.from_dict(_permission_detail)

        application_permission_detail = cls(
            emp_id=emp_id,
            name=name,
            brn_id=brn_id,
            role=role,
            type_=type_,
            workspace=workspace,
            permissions=permissions,
            has_existing_permissions=has_existing_permissions,
            permission_detail=permission_detail,
        )

        return application_permission_detail
