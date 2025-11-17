from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="COLOOKUP")


@_attrs_define
class COLOOKUP:
    id: int | Unset = UNSET
    name: None | str | Unset = UNSET
    des_1: None | str | Unset = UNSET
    des_2: None | str | Unset = UNSET
    des_3: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        des_1: None | str | Unset
        if isinstance(self.des_1, Unset):
            des_1 = UNSET
        else:
            des_1 = self.des_1

        des_2: None | str | Unset
        if isinstance(self.des_2, Unset):
            des_2 = UNSET
        else:
            des_2 = self.des_2

        des_3: None | str | Unset
        if isinstance(self.des_3, Unset):
            des_3 = UNSET
        else:
            des_3 = self.des_3

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if name is not UNSET:
            field_dict["Name"] = name
        if des_1 is not UNSET:
            field_dict["Des1"] = des_1
        if des_2 is not UNSET:
            field_dict["Des2"] = des_2
        if des_3 is not UNSET:
            field_dict["Des3"] = des_3
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        def _parse_des_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des_1 = _parse_des_1(d.pop("Des1", UNSET))

        def _parse_des_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des_2 = _parse_des_2(d.pop("Des2", UNSET))

        def _parse_des_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des_3 = _parse_des_3(d.pop("Des3", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        colookup = cls(
            id=id,
            name=name,
            des_1=des_1,
            des_2=des_2,
            des_3=des_3,
            ts=ts,
        )

        return colookup
