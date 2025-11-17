from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ACJEITM")


@_attrs_define
class ACJEITM:
    id: int | Unset = UNSET
    mca_id: None | str | Unset = UNSET
    amt_db: float | Unset = UNSET
    amt_cr: float | Unset = UNSET
    je_id: int | Unset = UNSET
    ctrl: None | str | Unset = UNSET
    xref: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        mca_id: None | str | Unset
        if isinstance(self.mca_id, Unset):
            mca_id = UNSET
        else:
            mca_id = self.mca_id

        amt_db = self.amt_db

        amt_cr = self.amt_cr

        je_id = self.je_id

        ctrl: None | str | Unset
        if isinstance(self.ctrl, Unset):
            ctrl = UNSET
        else:
            ctrl = self.ctrl

        xref: None | str | Unset
        if isinstance(self.xref, Unset):
            xref = UNSET
        else:
            xref = self.xref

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
        if mca_id is not UNSET:
            field_dict["McaId"] = mca_id
        if amt_db is not UNSET:
            field_dict["AmtDb"] = amt_db
        if amt_cr is not UNSET:
            field_dict["AmtCr"] = amt_cr
        if je_id is not UNSET:
            field_dict["JeId"] = je_id
        if ctrl is not UNSET:
            field_dict["Ctrl"] = ctrl
        if xref is not UNSET:
            field_dict["Xref"] = xref
        if des is not UNSET:
            field_dict["Des"] = des
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_mca_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id = _parse_mca_id(d.pop("McaId", UNSET))

        amt_db = d.pop("AmtDb", UNSET)

        amt_cr = d.pop("AmtCr", UNSET)

        je_id = d.pop("JeId", UNSET)

        def _parse_ctrl(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ctrl = _parse_ctrl(d.pop("Ctrl", UNSET))

        def _parse_xref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        xref = _parse_xref(d.pop("Xref", UNSET))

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

        acjeitm = cls(
            id=id,
            mca_id=mca_id,
            amt_db=amt_db,
            amt_cr=amt_cr,
            je_id=je_id,
            ctrl=ctrl,
            xref=xref,
            des=des,
            ts=ts,
        )

        return acjeitm
