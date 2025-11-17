from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ACJE")


@_attrs_define
class ACJE:
    id: int | Unset = UNSET
    origin: int | Unset = UNSET
    ref: None | str | Unset = UNSET
    not_id: int | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    date_post: datetime.datetime | Unset = UNSET
    posted: int | Unset = UNSET
    amt_db: float | Unset = UNSET
    amt_cr: float | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        origin = self.origin

        ref: None | str | Unset
        if isinstance(self.ref, Unset):
            ref = UNSET
        else:
            ref = self.ref

        not_id = self.not_id

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        date_post: str | Unset = UNSET
        if not isinstance(self.date_post, Unset):
            date_post = self.date_post.isoformat()

        posted = self.posted

        amt_db = self.amt_db

        amt_cr = self.amt_cr

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if origin is not UNSET:
            field_dict["Origin"] = origin
        if ref is not UNSET:
            field_dict["Ref"] = ref
        if not_id is not UNSET:
            field_dict["NotId"] = not_id
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if date_post is not UNSET:
            field_dict["DatePost"] = date_post
        if posted is not UNSET:
            field_dict["Posted"] = posted
        if amt_db is not UNSET:
            field_dict["AmtDb"] = amt_db
        if amt_cr is not UNSET:
            field_dict["AmtCr"] = amt_cr
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        origin = d.pop("Origin", UNSET)

        def _parse_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ref = _parse_ref(d.pop("Ref", UNSET))

        not_id = d.pop("NotId", UNSET)

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        _date_update = d.pop("DateUpdate", UNSET)
        date_update: datetime.datetime | Unset
        if isinstance(_date_update, Unset):
            date_update = UNSET
        else:
            date_update = isoparse(_date_update)

        _date_post = d.pop("DatePost", UNSET)
        date_post: datetime.datetime | Unset
        if isinstance(_date_post, Unset):
            date_post = UNSET
        else:
            date_post = isoparse(_date_post)

        posted = d.pop("Posted", UNSET)

        amt_db = d.pop("AmtDb", UNSET)

        amt_cr = d.pop("AmtCr", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        acje = cls(
            id=id,
            origin=origin,
            ref=ref,
            not_id=not_id,
            emp_id=emp_id,
            date_update=date_update,
            date_post=date_post,
            posted=posted,
            amt_db=amt_db,
            amt_cr=amt_cr,
            ts=ts,
        )

        return acje
