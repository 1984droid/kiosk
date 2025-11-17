from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="SVJOBITM")


@_attrs_define
class SVJOBITM:
    id: int | Unset = UNSET
    parent_itm_id: int | Unset = UNSET
    itm_typ: int | Unset = UNSET
    sv_itm: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    amt_reqd: float | Unset = UNSET
    amt_price: float | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        parent_itm_id = self.parent_itm_id

        itm_typ = self.itm_typ

        sv_itm: None | str | Unset
        if isinstance(self.sv_itm, Unset):
            sv_itm = UNSET
        else:
            sv_itm = self.sv_itm

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        amt_reqd = self.amt_reqd

        amt_price = self.amt_price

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
        if parent_itm_id is not UNSET:
            field_dict["ParentItmId"] = parent_itm_id
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if sv_itm is not UNSET:
            field_dict["SvItm"] = sv_itm
        if des is not UNSET:
            field_dict["Des"] = des
        if amt_reqd is not UNSET:
            field_dict["AmtReqd"] = amt_reqd
        if amt_price is not UNSET:
            field_dict["AmtPrice"] = amt_price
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

        parent_itm_id = d.pop("ParentItmId", UNSET)

        itm_typ = d.pop("ItmTyp", UNSET)

        def _parse_sv_itm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sv_itm = _parse_sv_itm(d.pop("SvItm", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        amt_reqd = d.pop("AmtReqd", UNSET)

        amt_price = d.pop("AmtPrice", UNSET)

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

        svjobitm = cls(
            id=id,
            parent_itm_id=parent_itm_id,
            itm_typ=itm_typ,
            sv_itm=sv_itm,
            des=des,
            amt_reqd=amt_reqd,
            amt_price=amt_price,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return svjobitm
