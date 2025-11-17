from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTSUB")


@_attrs_define
class PTSUB:
    prt_id: None | str | Unset = UNSET
    sub_prt_id: None | str | Unset = UNSET
    sub_des: None | str | Unset = UNSET
    sub_qty_oh: float | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        prt_id: None | str | Unset
        if isinstance(self.prt_id, Unset):
            prt_id = UNSET
        else:
            prt_id = self.prt_id

        sub_prt_id: None | str | Unset
        if isinstance(self.sub_prt_id, Unset):
            sub_prt_id = UNSET
        else:
            sub_prt_id = self.sub_prt_id

        sub_des: None | str | Unset
        if isinstance(self.sub_des, Unset):
            sub_des = UNSET
        else:
            sub_des = self.sub_des

        sub_qty_oh = self.sub_qty_oh

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if prt_id is not UNSET:
            field_dict["PrtId"] = prt_id
        if sub_prt_id is not UNSET:
            field_dict["SubPrtId"] = sub_prt_id
        if sub_des is not UNSET:
            field_dict["SubDes"] = sub_des
        if sub_qty_oh is not UNSET:
            field_dict["SubQtyOH"] = sub_qty_oh
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_id = _parse_prt_id(d.pop("PrtId", UNSET))

        def _parse_sub_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sub_prt_id = _parse_sub_prt_id(d.pop("SubPrtId", UNSET))

        def _parse_sub_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sub_des = _parse_sub_des(d.pop("SubDes", UNSET))

        sub_qty_oh = d.pop("SubQtyOH", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        ptsub = cls(
            prt_id=prt_id,
            sub_prt_id=sub_prt_id,
            sub_des=sub_des,
            sub_qty_oh=sub_qty_oh,
            ts=ts,
        )

        return ptsub
