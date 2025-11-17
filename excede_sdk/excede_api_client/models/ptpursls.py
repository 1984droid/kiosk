from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTPURSLS")


@_attrs_define
class PTPURSLS:
    itm_id: int | Unset = UNSET
    origin: int | Unset = UNSET
    offset_itm_id: int | Unset = UNSET
    filled: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        itm_id = self.itm_id

        origin = self.origin

        offset_itm_id = self.offset_itm_id

        filled = self.filled

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if itm_id is not UNSET:
            field_dict["ItmId"] = itm_id
        if origin is not UNSET:
            field_dict["Origin"] = origin
        if offset_itm_id is not UNSET:
            field_dict["OffsetItmId"] = offset_itm_id
        if filled is not UNSET:
            field_dict["Filled"] = filled
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        itm_id = d.pop("ItmId", UNSET)

        origin = d.pop("Origin", UNSET)

        offset_itm_id = d.pop("OffsetItmId", UNSET)

        filled = d.pop("Filled", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        ptpursls = cls(
            itm_id=itm_id,
            origin=origin,
            offset_itm_id=offset_itm_id,
            filled=filled,
            ts=ts,
        )

        return ptpursls
