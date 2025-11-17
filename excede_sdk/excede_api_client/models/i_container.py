from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="IContainer")


@_attrs_define
class IContainer:
    components: list[Any] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        components: list[Any] | None | Unset
        if isinstance(self.components, Unset):
            components = UNSET
        elif isinstance(self.components, list):
            components = self.components

        else:
            components = self.components

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if components is not UNSET:
            field_dict["Components"] = components

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_components(data: object) -> list[Any] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                components_type_0 = cast(list[Any], data)

                return components_type_0
            except:  # noqa: E722
                pass
            return cast(list[Any] | None | Unset, data)

        components = _parse_components(d.pop("Components", UNSET))

        i_container = cls(
            components=components,
        )

        return i_container
