from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sort_version import SortVersion


T = TypeVar("T", bound="CompareInfo")


@_attrs_define
class CompareInfo:
    name: None | str | Unset = UNSET
    version: SortVersion | Unset = UNSET
    lcid: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        version: dict[str, Any] | Unset = UNSET
        if not isinstance(self.version, Unset):
            version = self.version.to_dict()

        lcid = self.lcid

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["Name"] = name
        if version is not UNSET:
            field_dict["Version"] = version
        if lcid is not UNSET:
            field_dict["LCID"] = lcid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sort_version import SortVersion

        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        _version = d.pop("Version", UNSET)
        version: SortVersion | Unset
        if isinstance(_version, Unset):
            version = UNSET
        else:
            version = SortVersion.from_dict(_version)

        lcid = d.pop("LCID", UNSET)

        compare_info = cls(
            name=name,
            version=version,
            lcid=lcid,
        )

        return compare_info
