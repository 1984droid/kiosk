from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ACTXN")


@_attrs_define
class ACTXN:
    je_id: int | Unset = UNSET
    origin: int | Unset = UNSET
    ref: None | str | Unset = UNSET
    not_id: int | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    date_post: datetime.datetime | Unset = UNSET
    posted: int | Unset = UNSET
    mca_id: None | str | Unset = UNSET
    amt_db: float | Unset = UNSET
    amt_cr: float | Unset = UNSET
    ctrl: None | str | Unset = UNSET
    xref: None | str | Unset = UNSET
    itm_id: int | Unset = UNSET
    des: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        je_id = self.je_id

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

        mca_id: None | str | Unset
        if isinstance(self.mca_id, Unset):
            mca_id = UNSET
        else:
            mca_id = self.mca_id

        amt_db = self.amt_db

        amt_cr = self.amt_cr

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

        itm_id = self.itm_id

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if je_id is not UNSET:
            field_dict["JeId"] = je_id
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
        if mca_id is not UNSET:
            field_dict["McaId"] = mca_id
        if amt_db is not UNSET:
            field_dict["AmtDb"] = amt_db
        if amt_cr is not UNSET:
            field_dict["AmtCr"] = amt_cr
        if ctrl is not UNSET:
            field_dict["Ctrl"] = ctrl
        if xref is not UNSET:
            field_dict["Xref"] = xref
        if itm_id is not UNSET:
            field_dict["ItmId"] = itm_id
        if des is not UNSET:
            field_dict["Des"] = des

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        je_id = d.pop("JeId", UNSET)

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

        def _parse_mca_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id = _parse_mca_id(d.pop("McaId", UNSET))

        amt_db = d.pop("AmtDb", UNSET)

        amt_cr = d.pop("AmtCr", UNSET)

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

        itm_id = d.pop("ItmId", UNSET)

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        actxn = cls(
            je_id=je_id,
            origin=origin,
            ref=ref,
            not_id=not_id,
            emp_id=emp_id,
            date_update=date_update,
            date_post=date_post,
            posted=posted,
            mca_id=mca_id,
            amt_db=amt_db,
            amt_cr=amt_cr,
            ctrl=ctrl,
            xref=xref,
            itm_id=itm_id,
            des=des,
        )

        return actxn
