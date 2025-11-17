from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.i_site import ISite


T = TypeVar("T", bound="IComponent")


@_attrs_define
class IComponent:
    site: ISite | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        site: dict[str, Any] | Unset = UNSET
        if not isinstance(self.site, Unset):
            site = self.site.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if site is not UNSET:
            field_dict["Site"] = site

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.i_site import ISite

        d = dict(src_dict)
        _site = d.pop("Site", UNSET)
        site: ISite | Unset
        if isinstance(_site, Unset):
            site = UNSET
        else:
            site = ISite.from_dict(_site)

        i_component = cls(
            site=site,
        )

        return i_component
