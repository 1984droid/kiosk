from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="VHPURTYPAC")


@_attrs_define
class VHPURTYPAC:
    id: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    pur_typ_id: None | str | Unset = UNSET
    mca_id_adj: None | str | Unset = UNSET
    mca_id_hold_back: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        pur_typ_id: None | str | Unset
        if isinstance(self.pur_typ_id, Unset):
            pur_typ_id = UNSET
        else:
            pur_typ_id = self.pur_typ_id

        mca_id_adj: None | str | Unset
        if isinstance(self.mca_id_adj, Unset):
            mca_id_adj = UNSET
        else:
            mca_id_adj = self.mca_id_adj

        mca_id_hold_back: None | str | Unset
        if isinstance(self.mca_id_hold_back, Unset):
            mca_id_hold_back = UNSET
        else:
            mca_id_hold_back = self.mca_id_hold_back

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
        if pur_typ_id is not UNSET:
            field_dict["PurTypId"] = pur_typ_id
        if mca_id_adj is not UNSET:
            field_dict["McaIdAdj"] = mca_id_adj
        if mca_id_hold_back is not UNSET:
            field_dict["McaIdHoldBack"] = mca_id_hold_back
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

        def _parse_pur_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pur_typ_id = _parse_pur_typ_id(d.pop("PurTypId", UNSET))

        def _parse_mca_id_adj(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_adj = _parse_mca_id_adj(d.pop("McaIdAdj", UNSET))

        def _parse_mca_id_hold_back(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_hold_back = _parse_mca_id_hold_back(d.pop("McaIdHoldBack", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        vhpurtypac = cls(
            id=id,
            brn_id=brn_id,
            pur_typ_id=pur_typ_id,
            mca_id_adj=mca_id_adj,
            mca_id_hold_back=mca_id_hold_back,
            ts=ts,
        )

        return vhpurtypac
