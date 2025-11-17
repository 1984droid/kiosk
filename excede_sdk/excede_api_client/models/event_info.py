from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.event_attributes import EventAttributes
from ..models.member_types import MemberTypes
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_attribute_data import CustomAttributeData
    from ..models.method_info import MethodInfo
    from ..models.module import Module
    from ..models.type_ import Type


T = TypeVar("T", bound="EventInfo")


@_attrs_define
class EventInfo:
    name: None | str | Unset = UNSET
    declaring_type: Type | Unset = UNSET
    reflected_type: Type | Unset = UNSET
    module: Module | Unset = UNSET
    custom_attributes: list[CustomAttributeData] | None | Unset = UNSET
    is_collectible: bool | Unset = UNSET
    metadata_token: int | Unset = UNSET
    member_type: MemberTypes | Unset = UNSET
    attributes: EventAttributes | Unset = UNSET
    is_special_name: bool | Unset = UNSET
    add_method: MethodInfo | Unset = UNSET
    remove_method: MethodInfo | Unset = UNSET
    raise_method: MethodInfo | Unset = UNSET
    is_multicast: bool | Unset = UNSET
    event_handler_type: Type | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        declaring_type: dict[str, Any] | Unset = UNSET
        if not isinstance(self.declaring_type, Unset):
            declaring_type = self.declaring_type.to_dict()

        reflected_type: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reflected_type, Unset):
            reflected_type = self.reflected_type.to_dict()

        module: dict[str, Any] | Unset = UNSET
        if not isinstance(self.module, Unset):
            module = self.module.to_dict()

        custom_attributes: list[dict[str, Any]] | None | Unset
        if isinstance(self.custom_attributes, Unset):
            custom_attributes = UNSET
        elif isinstance(self.custom_attributes, list):
            custom_attributes = []
            for custom_attributes_type_0_item_data in self.custom_attributes:
                custom_attributes_type_0_item = custom_attributes_type_0_item_data.to_dict()
                custom_attributes.append(custom_attributes_type_0_item)

        else:
            custom_attributes = self.custom_attributes

        is_collectible = self.is_collectible

        metadata_token = self.metadata_token

        member_type: str | Unset = UNSET
        if not isinstance(self.member_type, Unset):
            member_type = self.member_type.value

        attributes: str | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = self.attributes.value

        is_special_name = self.is_special_name

        add_method: dict[str, Any] | Unset = UNSET
        if not isinstance(self.add_method, Unset):
            add_method = self.add_method.to_dict()

        remove_method: dict[str, Any] | Unset = UNSET
        if not isinstance(self.remove_method, Unset):
            remove_method = self.remove_method.to_dict()

        raise_method: dict[str, Any] | Unset = UNSET
        if not isinstance(self.raise_method, Unset):
            raise_method = self.raise_method.to_dict()

        is_multicast = self.is_multicast

        event_handler_type: dict[str, Any] | Unset = UNSET
        if not isinstance(self.event_handler_type, Unset):
            event_handler_type = self.event_handler_type.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["Name"] = name
        if declaring_type is not UNSET:
            field_dict["DeclaringType"] = declaring_type
        if reflected_type is not UNSET:
            field_dict["ReflectedType"] = reflected_type
        if module is not UNSET:
            field_dict["Module"] = module
        if custom_attributes is not UNSET:
            field_dict["CustomAttributes"] = custom_attributes
        if is_collectible is not UNSET:
            field_dict["IsCollectible"] = is_collectible
        if metadata_token is not UNSET:
            field_dict["MetadataToken"] = metadata_token
        if member_type is not UNSET:
            field_dict["MemberType"] = member_type
        if attributes is not UNSET:
            field_dict["Attributes"] = attributes
        if is_special_name is not UNSET:
            field_dict["IsSpecialName"] = is_special_name
        if add_method is not UNSET:
            field_dict["AddMethod"] = add_method
        if remove_method is not UNSET:
            field_dict["RemoveMethod"] = remove_method
        if raise_method is not UNSET:
            field_dict["RaiseMethod"] = raise_method
        if is_multicast is not UNSET:
            field_dict["IsMulticast"] = is_multicast
        if event_handler_type is not UNSET:
            field_dict["EventHandlerType"] = event_handler_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_attribute_data import CustomAttributeData
        from ..models.method_info import MethodInfo
        from ..models.module import Module
        from ..models.type_ import Type

        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        _declaring_type = d.pop("DeclaringType", UNSET)
        declaring_type: Type | Unset
        if isinstance(_declaring_type, Unset):
            declaring_type = UNSET
        else:
            declaring_type = Type.from_dict(_declaring_type)

        _reflected_type = d.pop("ReflectedType", UNSET)
        reflected_type: Type | Unset
        if isinstance(_reflected_type, Unset):
            reflected_type = UNSET
        else:
            reflected_type = Type.from_dict(_reflected_type)

        _module = d.pop("Module", UNSET)
        module: Module | Unset
        if isinstance(_module, Unset):
            module = UNSET
        else:
            module = Module.from_dict(_module)

        def _parse_custom_attributes(data: object) -> list[CustomAttributeData] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                custom_attributes_type_0 = []
                _custom_attributes_type_0 = data
                for custom_attributes_type_0_item_data in _custom_attributes_type_0:
                    custom_attributes_type_0_item = CustomAttributeData.from_dict(custom_attributes_type_0_item_data)

                    custom_attributes_type_0.append(custom_attributes_type_0_item)

                return custom_attributes_type_0
            except:  # noqa: E722
                pass
            return cast(list[CustomAttributeData] | None | Unset, data)

        custom_attributes = _parse_custom_attributes(d.pop("CustomAttributes", UNSET))

        is_collectible = d.pop("IsCollectible", UNSET)

        metadata_token = d.pop("MetadataToken", UNSET)

        _member_type = d.pop("MemberType", UNSET)
        member_type: MemberTypes | Unset
        if isinstance(_member_type, Unset):
            member_type = UNSET
        else:
            member_type = MemberTypes(_member_type)

        _attributes = d.pop("Attributes", UNSET)
        attributes: EventAttributes | Unset
        if isinstance(_attributes, Unset):
            attributes = UNSET
        else:
            attributes = EventAttributes(_attributes)

        is_special_name = d.pop("IsSpecialName", UNSET)

        _add_method = d.pop("AddMethod", UNSET)
        add_method: MethodInfo | Unset
        if isinstance(_add_method, Unset):
            add_method = UNSET
        else:
            add_method = MethodInfo.from_dict(_add_method)

        _remove_method = d.pop("RemoveMethod", UNSET)
        remove_method: MethodInfo | Unset
        if isinstance(_remove_method, Unset):
            remove_method = UNSET
        else:
            remove_method = MethodInfo.from_dict(_remove_method)

        _raise_method = d.pop("RaiseMethod", UNSET)
        raise_method: MethodInfo | Unset
        if isinstance(_raise_method, Unset):
            raise_method = UNSET
        else:
            raise_method = MethodInfo.from_dict(_raise_method)

        is_multicast = d.pop("IsMulticast", UNSET)

        _event_handler_type = d.pop("EventHandlerType", UNSET)
        event_handler_type: Type | Unset
        if isinstance(_event_handler_type, Unset):
            event_handler_type = UNSET
        else:
            event_handler_type = Type.from_dict(_event_handler_type)

        event_info = cls(
            name=name,
            declaring_type=declaring_type,
            reflected_type=reflected_type,
            module=module,
            custom_attributes=custom_attributes,
            is_collectible=is_collectible,
            metadata_token=metadata_token,
            member_type=member_type,
            attributes=attributes,
            is_special_name=is_special_name,
            add_method=add_method,
            remove_method=remove_method,
            raise_method=raise_method,
            is_multicast=is_multicast,
            event_handler_type=event_handler_type,
        )

        return event_info
