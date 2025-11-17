from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="COCTLPUR")


@_attrs_define
class COCTLPUR:
    id: None | str | Unset = UNSET
    pur_id_auto: int | Unset = UNSET
    pur_id_prefix: None | str | Unset = UNSET
    pur_id_last: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        pur_id_auto = self.pur_id_auto

        pur_id_prefix: None | str | Unset
        if isinstance(self.pur_id_prefix, Unset):
            pur_id_prefix = UNSET
        else:
            pur_id_prefix = self.pur_id_prefix

        pur_id_last = self.pur_id_last

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if pur_id_auto is not UNSET:
            field_dict["PurIdAuto"] = pur_id_auto
        if pur_id_prefix is not UNSET:
            field_dict["PurIdPrefix"] = pur_id_prefix
        if pur_id_last is not UNSET:
            field_dict["PurIdLast"] = pur_id_last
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

        pur_id_auto = d.pop("PurIdAuto", UNSET)

        def _parse_pur_id_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pur_id_prefix = _parse_pur_id_prefix(d.pop("PurIdPrefix", UNSET))

        pur_id_last = d.pop("PurIdLast", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        coctlpur = cls(
            id=id,
            pur_id_auto=pur_id_auto,
            pur_id_prefix=pur_id_prefix,
            pur_id_last=pur_id_last,
            ts=ts,
        )

        return coctlpur
