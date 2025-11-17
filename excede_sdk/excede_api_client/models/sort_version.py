from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SortVersion")


@_attrs_define
class SortVersion:
    full_version: int | Unset = UNSET
    sort_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        full_version = self.full_version

        sort_id: str | Unset = UNSET
        if not isinstance(self.sort_id, Unset):
            sort_id = str(self.sort_id)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if full_version is not UNSET:
            field_dict["FullVersion"] = full_version
        if sort_id is not UNSET:
            field_dict["SortId"] = sort_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        full_version = d.pop("FullVersion", UNSET)

        _sort_id = d.pop("SortId", UNSET)
        sort_id: UUID | Unset
        if isinstance(_sort_id, Unset):
            sort_id = UNSET
        else:
            sort_id = UUID(_sort_id)

        sort_version = cls(
            full_version=full_version,
            sort_id=sort_id,
        )

        return sort_version
