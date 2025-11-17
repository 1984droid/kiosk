from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AlertItemRequest")


@_attrs_define
class AlertItemRequest:
    brn_id: None | str | Unset = UNSET
    typ: int | Unset = UNSET
    des: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        typ = self.typ

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if typ is not UNSET:
            field_dict["Typ"] = typ
        if des is not UNSET:
            field_dict["Des"] = des

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        typ = d.pop("Typ", UNSET)

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        alert_item_request = cls(
            brn_id=brn_id,
            typ=typ,
            des=des,
        )

        return alert_item_request
