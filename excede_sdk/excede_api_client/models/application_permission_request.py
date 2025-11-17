from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ApplicationPermissionRequest")


@_attrs_define
class ApplicationPermissionRequest:
    emp_id: None | str | Unset = UNSET
    wsp_id: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        wsp_id = self.wsp_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if wsp_id is not UNSET:
            field_dict["WspId"] = wsp_id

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

        wsp_id = d.pop("WspId", UNSET)

        application_permission_request = cls(
            emp_id=emp_id,
            wsp_id=wsp_id,
        )

        return application_permission_request
