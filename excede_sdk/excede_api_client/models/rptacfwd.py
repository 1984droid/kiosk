from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="RPTACFWD")


@_attrs_define
class RPTACFWD:
    mca_id: None | str | Unset = UNSET
    ctrl: None | str | Unset = UNSET
    xref: None | str | Unset = UNSET
    je_id: int | Unset = UNSET
    origin: None | str | Unset = UNSET
    date_post: datetime.datetime | Unset = UNSET
    amt_db: float | Unset = UNSET
    amt_cr: float | Unset = UNSET
    des: None | str | Unset = UNSET
    ctrl_des: None | str | Unset = UNSET
    xref_des: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        mca_id: None | str | Unset
        if isinstance(self.mca_id, Unset):
            mca_id = UNSET
        else:
            mca_id = self.mca_id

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

        je_id = self.je_id

        origin: None | str | Unset
        if isinstance(self.origin, Unset):
            origin = UNSET
        else:
            origin = self.origin

        date_post: str | Unset = UNSET
        if not isinstance(self.date_post, Unset):
            date_post = self.date_post.isoformat()

        amt_db = self.amt_db

        amt_cr = self.amt_cr

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        ctrl_des: None | str | Unset
        if isinstance(self.ctrl_des, Unset):
            ctrl_des = UNSET
        else:
            ctrl_des = self.ctrl_des

        xref_des: None | str | Unset
        if isinstance(self.xref_des, Unset):
            xref_des = UNSET
        else:
            xref_des = self.xref_des

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if mca_id is not UNSET:
            field_dict["McaId"] = mca_id
        if ctrl is not UNSET:
            field_dict["Ctrl"] = ctrl
        if xref is not UNSET:
            field_dict["Xref"] = xref
        if je_id is not UNSET:
            field_dict["JeId"] = je_id
        if origin is not UNSET:
            field_dict["Origin"] = origin
        if date_post is not UNSET:
            field_dict["DatePost"] = date_post
        if amt_db is not UNSET:
            field_dict["AmtDb"] = amt_db
        if amt_cr is not UNSET:
            field_dict["AmtCr"] = amt_cr
        if des is not UNSET:
            field_dict["Des"] = des
        if ctrl_des is not UNSET:
            field_dict["CtrlDes"] = ctrl_des
        if xref_des is not UNSET:
            field_dict["XrefDes"] = xref_des

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_mca_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id = _parse_mca_id(d.pop("McaId", UNSET))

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

        je_id = d.pop("JeId", UNSET)

        def _parse_origin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        origin = _parse_origin(d.pop("Origin", UNSET))

        _date_post = d.pop("DatePost", UNSET)
        date_post: datetime.datetime | Unset
        if isinstance(_date_post, Unset):
            date_post = UNSET
        else:
            date_post = isoparse(_date_post)

        amt_db = d.pop("AmtDb", UNSET)

        amt_cr = d.pop("AmtCr", UNSET)

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_ctrl_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ctrl_des = _parse_ctrl_des(d.pop("CtrlDes", UNSET))

        def _parse_xref_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        xref_des = _parse_xref_des(d.pop("XrefDes", UNSET))

        rptacfwd = cls(
            mca_id=mca_id,
            ctrl=ctrl,
            xref=xref,
            je_id=je_id,
            origin=origin,
            date_post=date_post,
            amt_db=amt_db,
            amt_cr=amt_cr,
            des=des,
            ctrl_des=ctrl_des,
            xref_des=xref_des,
        )

        return rptacfwd
