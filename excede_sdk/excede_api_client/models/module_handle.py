from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModuleHandle")


@_attrs_define
class ModuleHandle:
    md_stream_version: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        md_stream_version = self.md_stream_version

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if md_stream_version is not UNSET:
            field_dict["MDStreamVersion"] = md_stream_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        md_stream_version = d.pop("MDStreamVersion", UNSET)

        module_handle = cls(
            md_stream_version=md_stream_version,
        )

        return module_handle
