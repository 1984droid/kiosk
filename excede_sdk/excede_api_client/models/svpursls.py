from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SVPURSLS")


@_attrs_define
class SVPURSLS:
    itm_id: int | Unset = UNSET
    offset_itm_id: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        itm_id = self.itm_id

        offset_itm_id = self.offset_itm_id

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if itm_id is not UNSET:
            field_dict["ItmId"] = itm_id
        if offset_itm_id is not UNSET:
            field_dict["OffsetItmId"] = offset_itm_id
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        itm_id = d.pop("ItmId", UNSET)

        offset_itm_id = d.pop("OffsetItmId", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        svpursls = cls(
            itm_id=itm_id,
            offset_itm_id=offset_itm_id,
            ts=ts,
        )

        return svpursls
