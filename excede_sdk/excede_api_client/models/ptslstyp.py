from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTSLSTYP")


@_attrs_define
class PTSLSTYP:
    id: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    sls_typ: int | Unset = UNSET
    reqd_unt_id: int | Unset = UNSET
    auto_xref: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        sls_typ = self.sls_typ

        reqd_unt_id = self.reqd_unt_id

        auto_xref = self.auto_xref

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if des is not UNSET:
            field_dict["Des"] = des
        if sls_typ is not UNSET:
            field_dict["SlsTyp"] = sls_typ
        if reqd_unt_id is not UNSET:
            field_dict["ReqdUntId"] = reqd_unt_id
        if auto_xref is not UNSET:
            field_dict["AutoXref"] = auto_xref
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

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        sls_typ = d.pop("SlsTyp", UNSET)

        reqd_unt_id = d.pop("ReqdUntId", UNSET)

        auto_xref = d.pop("AutoXref", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        ptslstyp = cls(
            id=id,
            des=des,
            sls_typ=sls_typ,
            reqd_unt_id=reqd_unt_id,
            auto_xref=auto_xref,
            ts=ts,
        )

        return ptslstyp
