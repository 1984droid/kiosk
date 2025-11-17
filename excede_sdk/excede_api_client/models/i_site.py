from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.i_component import IComponent
    from ..models.i_container import IContainer


T = TypeVar("T", bound="ISite")


@_attrs_define
class ISite:
    component: IComponent | Unset = UNSET
    container: IContainer | Unset = UNSET
    design_mode: bool | Unset = UNSET
    name: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        component: dict[str, Any] | Unset = UNSET
        if not isinstance(self.component, Unset):
            component = self.component.to_dict()

        container: dict[str, Any] | Unset = UNSET
        if not isinstance(self.container, Unset):
            container = self.container.to_dict()

        design_mode = self.design_mode

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if component is not UNSET:
            field_dict["Component"] = component
        if container is not UNSET:
            field_dict["Container"] = container
        if design_mode is not UNSET:
            field_dict["DesignMode"] = design_mode
        if name is not UNSET:
            field_dict["Name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.i_component import IComponent
        from ..models.i_container import IContainer

        d = dict(src_dict)
        _component = d.pop("Component", UNSET)
        component: IComponent | Unset
        if isinstance(_component, Unset):
            component = UNSET
        else:
            component = IComponent.from_dict(_component)

        _container = d.pop("Container", UNSET)
        container: IContainer | Unset
        if isinstance(_container, Unset):
            container = UNSET
        else:
            container = IContainer.from_dict(_container)

        design_mode = d.pop("DesignMode", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        i_site = cls(
            component=component,
            container=container,
            design_mode=design_mode,
            name=name,
        )

        return i_site
