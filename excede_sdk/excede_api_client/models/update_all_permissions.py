from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.application_permission import ApplicationPermission
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.db_search_criteria import DbSearchCriteria


T = TypeVar("T", bound="UpdateAllPermissions")


@_attrs_define
class UpdateAllPermissions:
    permission: ApplicationPermission | Unset = UNSET
    """ Permission flag that uses shifted bits (power of 2) """
    toggle_permission: bool | Unset = UNSET
    search_criteria: DbSearchCriteria | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        permission: str | Unset = UNSET
        if not isinstance(self.permission, Unset):
            permission = self.permission.value

        toggle_permission = self.toggle_permission

        search_criteria: dict[str, Any] | Unset = UNSET
        if not isinstance(self.search_criteria, Unset):
            search_criteria = self.search_criteria.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if permission is not UNSET:
            field_dict["Permission"] = permission
        if toggle_permission is not UNSET:
            field_dict["TogglePermission"] = toggle_permission
        if search_criteria is not UNSET:
            field_dict["SearchCriteria"] = search_criteria

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.db_search_criteria import DbSearchCriteria

        d = dict(src_dict)
        _permission = d.pop("Permission", UNSET)
        permission: ApplicationPermission | Unset
        if isinstance(_permission, Unset):
            permission = UNSET
        else:
            permission = ApplicationPermission(_permission)

        toggle_permission = d.pop("TogglePermission", UNSET)

        _search_criteria = d.pop("SearchCriteria", UNSET)
        search_criteria: DbSearchCriteria | Unset
        if isinstance(_search_criteria, Unset):
            search_criteria = UNSET
        else:
            search_criteria = DbSearchCriteria.from_dict(_search_criteria)

        update_all_permissions = cls(
            permission=permission,
            toggle_permission=toggle_permission,
            search_criteria=search_criteria,
        )

        return update_all_permissions
