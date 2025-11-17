from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserDisclaimerType")


@_attrs_define
class UserDisclaimerType:
    typ: int | Unset = UNSET
    name: None | str | Unset = UNSET
    des: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        typ = self.typ

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if typ is not UNSET:
            field_dict["Typ"] = typ
        if name is not UNSET:
            field_dict["Name"] = name
        if des is not UNSET:
            field_dict["Des"] = des

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        typ = d.pop("Typ", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        user_disclaimer_type = cls(
            typ=typ,
            name=name,
            des=des,
        )

        return user_disclaimer_type
