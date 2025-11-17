from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="FLCTL")


@_attrs_define
class FLCTL:
    id: None | str | Unset = UNSET
    sls_id_auto: int | Unset = UNSET
    sls_id_prefix: None | str | Unset = UNSET
    sls_id_last: int | Unset = UNSET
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

        sls_id_auto = self.sls_id_auto

        sls_id_prefix: None | str | Unset
        if isinstance(self.sls_id_prefix, Unset):
            sls_id_prefix = UNSET
        else:
            sls_id_prefix = self.sls_id_prefix

        sls_id_last = self.sls_id_last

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
        if sls_id_auto is not UNSET:
            field_dict["SlsIdAuto"] = sls_id_auto
        if sls_id_prefix is not UNSET:
            field_dict["SlsIdPrefix"] = sls_id_prefix
        if sls_id_last is not UNSET:
            field_dict["SlsIdLast"] = sls_id_last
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

        sls_id_auto = d.pop("SlsIdAuto", UNSET)

        def _parse_sls_id_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_id_prefix = _parse_sls_id_prefix(d.pop("SlsIdPrefix", UNSET))

        sls_id_last = d.pop("SlsIdLast", UNSET)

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

        flctl = cls(
            id=id,
            sls_id_auto=sls_id_auto,
            sls_id_prefix=sls_id_prefix,
            sls_id_last=sls_id_last,
            pur_id_auto=pur_id_auto,
            pur_id_prefix=pur_id_prefix,
            pur_id_last=pur_id_last,
            ts=ts,
        )

        return flctl
