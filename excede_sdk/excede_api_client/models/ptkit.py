from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTKIT")


@_attrs_define
class PTKIT:
    prt_id: None | str | Unset = UNSET
    kit_prt_id: None | str | Unset = UNSET
    kit_des: None | str | Unset = UNSET
    kit_qty: float | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        prt_id: None | str | Unset
        if isinstance(self.prt_id, Unset):
            prt_id = UNSET
        else:
            prt_id = self.prt_id

        kit_prt_id: None | str | Unset
        if isinstance(self.kit_prt_id, Unset):
            kit_prt_id = UNSET
        else:
            kit_prt_id = self.kit_prt_id

        kit_des: None | str | Unset
        if isinstance(self.kit_des, Unset):
            kit_des = UNSET
        else:
            kit_des = self.kit_des

        kit_qty = self.kit_qty

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if prt_id is not UNSET:
            field_dict["PrtId"] = prt_id
        if kit_prt_id is not UNSET:
            field_dict["KitPrtId"] = kit_prt_id
        if kit_des is not UNSET:
            field_dict["KitDes"] = kit_des
        if kit_qty is not UNSET:
            field_dict["KitQty"] = kit_qty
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

        def _parse_kit_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        kit_prt_id = _parse_kit_prt_id(d.pop("KitPrtId", UNSET))

        def _parse_kit_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        kit_des = _parse_kit_des(d.pop("KitDes", UNSET))

        kit_qty = d.pop("KitQty", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        ptkit = cls(
            prt_id=prt_id,
            kit_prt_id=kit_prt_id,
            kit_des=kit_des,
            kit_qty=kit_qty,
            ts=ts,
        )

        return ptkit
