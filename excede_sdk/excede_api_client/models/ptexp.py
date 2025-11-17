from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTEXP")


@_attrs_define
class PTEXP:
    itm_id: int | Unset = UNSET
    origin: int | Unset = UNSET
    reason: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        itm_id = self.itm_id

        origin = self.origin

        reason = self.reason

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
        if reason is not UNSET:
            field_dict["Reason"] = reason
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        itm_id = d.pop("ItmId", UNSET)

        origin = d.pop("Origin", UNSET)

        reason = d.pop("Reason", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        ptexp = cls(
            itm_id=itm_id,
            origin=origin,
            reason=reason,
            ts=ts,
        )

        return ptexp
