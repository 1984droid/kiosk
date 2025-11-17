from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="COBRNDCS")


@_attrs_define
class COBRNDCS:
    id: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    typ: int | Unset = UNSET
    locked: int | Unset = UNSET
    count_items: int | Unset = UNSET
    des: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        typ = self.typ

        locked = self.locked

        count_items = self.count_items

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if typ is not UNSET:
            field_dict["Typ"] = typ
        if locked is not UNSET:
            field_dict["Locked"] = locked
        if count_items is not UNSET:
            field_dict["CountItems"] = count_items
        if des is not UNSET:
            field_dict["Des"] = des
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        typ = d.pop("Typ", UNSET)

        locked = d.pop("Locked", UNSET)

        count_items = d.pop("CountItems", UNSET)

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        cobrndcs = cls(
            id=id,
            brn_id=brn_id,
            typ=typ,
            locked=locked,
            count_items=count_items,
            des=des,
            ts=ts,
        )

        return cobrndcs
