from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSAMACRCRITM")


@_attrs_define
class PSAMACRCRITM:
    id: int | Unset = UNSET
    rcr_id: None | str | Unset = UNSET
    ctrl: None | str | Unset = UNSET
    asset_typ: int | None | Unset = UNSET
    date_start: datetime.datetime | Unset = UNSET
    date_prev: datetime.datetime | None | Unset = UNSET
    date_next: datetime.datetime | Unset = UNSET
    date_expire: datetime.datetime | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    mca_id_credit: None | str | Unset = UNSET
    inactive: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        rcr_id: None | str | Unset
        if isinstance(self.rcr_id, Unset):
            rcr_id = UNSET
        else:
            rcr_id = self.rcr_id

        ctrl: None | str | Unset
        if isinstance(self.ctrl, Unset):
            ctrl = UNSET
        else:
            ctrl = self.ctrl

        asset_typ: int | None | Unset
        if isinstance(self.asset_typ, Unset):
            asset_typ = UNSET
        else:
            asset_typ = self.asset_typ

        date_start: str | Unset = UNSET
        if not isinstance(self.date_start, Unset):
            date_start = self.date_start.isoformat()

        date_prev: None | str | Unset
        if isinstance(self.date_prev, Unset):
            date_prev = UNSET
        elif isinstance(self.date_prev, datetime.datetime):
            date_prev = self.date_prev.isoformat()
        else:
            date_prev = self.date_prev

        date_next: str | Unset = UNSET
        if not isinstance(self.date_next, Unset):
            date_next = self.date_next.isoformat()

        date_expire: str | Unset = UNSET
        if not isinstance(self.date_expire, Unset):
            date_expire = self.date_expire.isoformat()

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        mca_id_credit: None | str | Unset
        if isinstance(self.mca_id_credit, Unset):
            mca_id_credit = UNSET
        else:
            mca_id_credit = self.mca_id_credit

        inactive = self.inactive

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if rcr_id is not UNSET:
            field_dict["RcrId"] = rcr_id
        if ctrl is not UNSET:
            field_dict["Ctrl"] = ctrl
        if asset_typ is not UNSET:
            field_dict["AssetTyp"] = asset_typ
        if date_start is not UNSET:
            field_dict["DateStart"] = date_start
        if date_prev is not UNSET:
            field_dict["DatePrev"] = date_prev
        if date_next is not UNSET:
            field_dict["DateNext"] = date_next
        if date_expire is not UNSET:
            field_dict["DateExpire"] = date_expire
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if mca_id_credit is not UNSET:
            field_dict["McaIdCredit"] = mca_id_credit
        if inactive is not UNSET:
            field_dict["Inactive"] = inactive
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_rcr_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rcr_id = _parse_rcr_id(d.pop("RcrId", UNSET))

        def _parse_ctrl(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ctrl = _parse_ctrl(d.pop("Ctrl", UNSET))

        def _parse_asset_typ(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        asset_typ = _parse_asset_typ(d.pop("AssetTyp", UNSET))

        _date_start = d.pop("DateStart", UNSET)
        date_start: datetime.datetime | Unset
        if isinstance(_date_start, Unset):
            date_start = UNSET
        else:
            date_start = isoparse(_date_start)

        def _parse_date_prev(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_prev_type_0 = isoparse(data)

                return date_prev_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_prev = _parse_date_prev(d.pop("DatePrev", UNSET))

        _date_next = d.pop("DateNext", UNSET)
        date_next: datetime.datetime | Unset
        if isinstance(_date_next, Unset):
            date_next = UNSET
        else:
            date_next = isoparse(_date_next)

        _date_expire = d.pop("DateExpire", UNSET)
        date_expire: datetime.datetime | Unset
        if isinstance(_date_expire, Unset):
            date_expire = UNSET
        else:
            date_expire = isoparse(_date_expire)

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

        def _parse_mca_id_credit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_credit = _parse_mca_id_credit(d.pop("McaIdCredit", UNSET))

        inactive = d.pop("Inactive", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        psamacrcritm = cls(
            id=id,
            rcr_id=rcr_id,
            ctrl=ctrl,
            asset_typ=asset_typ,
            date_start=date_start,
            date_prev=date_prev,
            date_next=date_next,
            date_expire=date_expire,
            date_create=date_create,
            date_update=date_update,
            mca_id_credit=mca_id_credit,
            inactive=inactive,
            ts=ts,
        )

        return psamacrcritm
