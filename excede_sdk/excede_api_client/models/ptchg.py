from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTCHG")


@_attrs_define
class PTCHG:
    id: int | Unset = UNSET
    prt_id: None | str | Unset = UNSET
    itm_typ: int | Unset = UNSET
    pt_itm: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        prt_id: None | str | Unset
        if isinstance(self.prt_id, Unset):
            prt_id = UNSET
        else:
            prt_id = self.prt_id

        itm_typ = self.itm_typ

        pt_itm: None | str | Unset
        if isinstance(self.pt_itm, Unset):
            pt_itm = UNSET
        else:
            pt_itm = self.pt_itm

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if prt_id is not UNSET:
            field_dict["PrtId"] = prt_id
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if pt_itm is not UNSET:
            field_dict["PtItm"] = pt_itm
        if des is not UNSET:
            field_dict["Des"] = des
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_id = _parse_prt_id(d.pop("PrtId", UNSET))

        itm_typ = d.pop("ItmTyp", UNSET)

        def _parse_pt_itm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pt_itm = _parse_pt_itm(d.pop("PtItm", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        _date_create = d.pop("DateCreate", UNSET)
        date_create: datetime.datetime | Unset
        if isinstance(_date_create, Unset):
            date_create = UNSET
        else:
            date_create = isoparse(_date_create)

        _date_update = d.pop("DateUpdate", UNSET)
        date_update: datetime.datetime | Unset
        if isinstance(_date_update, Unset):
            date_update = UNSET
        else:
            date_update = isoparse(_date_update)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        ptchg = cls(
            id=id,
            prt_id=prt_id,
            itm_typ=itm_typ,
            pt_itm=pt_itm,
            des=des,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return ptchg
