from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="LRCTL")


@_attrs_define
class LRCTL:
    id: None | str | Unset = UNSET
    con_id_auto: int | Unset = UNSET
    con_id_prefix: None | str | Unset = UNSET
    con_id_last: int | Unset = UNSET
    bil_id_auto: int | Unset = UNSET
    bil_id_prefix: None | str | Unset = UNSET
    bil_id_last: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        con_id_auto = self.con_id_auto

        con_id_prefix: None | str | Unset
        if isinstance(self.con_id_prefix, Unset):
            con_id_prefix = UNSET
        else:
            con_id_prefix = self.con_id_prefix

        con_id_last = self.con_id_last

        bil_id_auto = self.bil_id_auto

        bil_id_prefix: None | str | Unset
        if isinstance(self.bil_id_prefix, Unset):
            bil_id_prefix = UNSET
        else:
            bil_id_prefix = self.bil_id_prefix

        bil_id_last = self.bil_id_last

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if con_id_auto is not UNSET:
            field_dict["ConIdAuto"] = con_id_auto
        if con_id_prefix is not UNSET:
            field_dict["ConIdPrefix"] = con_id_prefix
        if con_id_last is not UNSET:
            field_dict["ConIdLast"] = con_id_last
        if bil_id_auto is not UNSET:
            field_dict["BilIdAuto"] = bil_id_auto
        if bil_id_prefix is not UNSET:
            field_dict["BilIdPrefix"] = bil_id_prefix
        if bil_id_last is not UNSET:
            field_dict["BilIdLast"] = bil_id_last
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

        con_id_auto = d.pop("ConIdAuto", UNSET)

        def _parse_con_id_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        con_id_prefix = _parse_con_id_prefix(d.pop("ConIdPrefix", UNSET))

        con_id_last = d.pop("ConIdLast", UNSET)

        bil_id_auto = d.pop("BilIdAuto", UNSET)

        def _parse_bil_id_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bil_id_prefix = _parse_bil_id_prefix(d.pop("BilIdPrefix", UNSET))

        bil_id_last = d.pop("BilIdLast", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        lrctl = cls(
            id=id,
            con_id_auto=con_id_auto,
            con_id_prefix=con_id_prefix,
            con_id_last=con_id_last,
            bil_id_auto=bil_id_auto,
            bil_id_prefix=bil_id_prefix,
            bil_id_last=bil_id_last,
            ts=ts,
        )

        return lrctl
