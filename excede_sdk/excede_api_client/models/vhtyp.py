from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="VHTYP")


@_attrs_define
class VHTYP:
    id: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    des_alternate: None | str | Unset = UNSET
    typ: int | Unset = UNSET
    count_items: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        des_alternate: None | str | Unset
        if isinstance(self.des_alternate, Unset):
            des_alternate = UNSET
        else:
            des_alternate = self.des_alternate

        typ = self.typ

        count_items = self.count_items

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if des is not UNSET:
            field_dict["Des"] = des
        if des_alternate is not UNSET:
            field_dict["DesAlternate"] = des_alternate
        if typ is not UNSET:
            field_dict["Typ"] = typ
        if count_items is not UNSET:
            field_dict["CountItems"] = count_items
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("Id", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_des_alternate(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des_alternate = _parse_des_alternate(d.pop("DesAlternate", UNSET))

        typ = d.pop("Typ", UNSET)

        count_items = d.pop("CountItems", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        vhtyp = cls(
            id=id,
            des=des,
            des_alternate=des_alternate,
            typ=typ,
            count_items=count_items,
            ts=ts,
        )

        return vhtyp
