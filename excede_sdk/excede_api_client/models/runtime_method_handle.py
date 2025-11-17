from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.int_ptr import IntPtr


T = TypeVar("T", bound="RuntimeMethodHandle")


@_attrs_define
class RuntimeMethodHandle:
    value: IntPtr | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        value: dict[str, Any] | Unset = UNSET
        if not isinstance(self.value, Unset):
            value = self.value.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if value is not UNSET:
            field_dict["Value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.int_ptr import IntPtr

        d = dict(src_dict)
        _value = d.pop("Value", UNSET)
        value: IntPtr | Unset
        if isinstance(_value, Unset):
            value = UNSET
        else:
            value = IntPtr.from_dict(_value)

        runtime_method_handle = cls(
            value=value,
        )

        return runtime_method_handle
