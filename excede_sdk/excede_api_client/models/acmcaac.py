from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ACMCAAC")


@_attrs_define
class ACMCAAC:
    id: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    mca_id: None | str | Unset = UNSET
    mca_id_pct: None | str | Unset = UNSET
    pct: float | Unset = UNSET
    des: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        mca_id: None | str | Unset
        if isinstance(self.mca_id, Unset):
            mca_id = UNSET
        else:
            mca_id = self.mca_id

        mca_id_pct: None | str | Unset
        if isinstance(self.mca_id_pct, Unset):
            mca_id_pct = UNSET
        else:
            mca_id_pct = self.mca_id_pct

        pct = self.pct

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if mca_id is not UNSET:
            field_dict["McaId"] = mca_id
        if mca_id_pct is not UNSET:
            field_dict["McaIdPct"] = mca_id_pct
        if pct is not UNSET:
            field_dict["Pct"] = pct
        if des is not UNSET:
            field_dict["Des"] = des
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_mca_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id = _parse_mca_id(d.pop("McaId", UNSET))

        def _parse_mca_id_pct(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_pct = _parse_mca_id_pct(d.pop("McaIdPct", UNSET))

        pct = d.pop("Pct", UNSET)

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        acmcaac = cls(
            id=id,
            brn_id=brn_id,
            mca_id=mca_id,
            mca_id_pct=mca_id_pct,
            pct=pct,
            des=des,
            ts=ts,
        )

        return acmcaac
