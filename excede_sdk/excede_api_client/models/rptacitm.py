from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="RPTACITM")


@_attrs_define
class RPTACITM:
    mca_id: None | str | Unset = UNSET
    ctrl: None | str | Unset = UNSET
    xref: None | str | Unset = UNSET
    je_id: int | Unset = UNSET
    origin_des: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    amt_due: float | Unset = UNSET
    date_create: datetime.datetime | None | Unset = UNSET
    date_due: datetime.datetime | None | Unset = UNSET
    ref_other: None | str | Unset = UNSET
    ctrl_des: None | str | Unset = UNSET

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

        origin_des: None | str | Unset
        if isinstance(self.origin_des, Unset):
            origin_des = UNSET
        else:
            origin_des = self.origin_des

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        amt_due = self.amt_due

        date_create: None | str | Unset
        if isinstance(self.date_create, Unset):
            date_create = UNSET
        elif isinstance(self.date_create, datetime.datetime):
            date_create = self.date_create.isoformat()
        else:
            date_create = self.date_create

        date_due: None | str | Unset
        if isinstance(self.date_due, Unset):
            date_due = UNSET
        elif isinstance(self.date_due, datetime.datetime):
            date_due = self.date_due.isoformat()
        else:
            date_due = self.date_due

        ref_other: None | str | Unset
        if isinstance(self.ref_other, Unset):
            ref_other = UNSET
        else:
            ref_other = self.ref_other

        ctrl_des: None | str | Unset
        if isinstance(self.ctrl_des, Unset):
            ctrl_des = UNSET
        else:
            ctrl_des = self.ctrl_des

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
        if origin_des is not UNSET:
            field_dict["OriginDes"] = origin_des
        if des is not UNSET:
            field_dict["Des"] = des
        if amt_due is not UNSET:
            field_dict["AmtDue"] = amt_due
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_due is not UNSET:
            field_dict["DateDue"] = date_due
        if ref_other is not UNSET:
            field_dict["RefOther"] = ref_other
        if ctrl_des is not UNSET:
            field_dict["CtrlDes"] = ctrl_des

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

        def _parse_origin_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        origin_des = _parse_origin_des(d.pop("OriginDes", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        amt_due = d.pop("AmtDue", UNSET)

        def _parse_date_create(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_create_type_0 = isoparse(data)

                return date_create_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_create = _parse_date_create(d.pop("DateCreate", UNSET))

        def _parse_date_due(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_due_type_0 = isoparse(data)

                return date_due_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_due = _parse_date_due(d.pop("DateDue", UNSET))

        def _parse_ref_other(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ref_other = _parse_ref_other(d.pop("RefOther", UNSET))

        def _parse_ctrl_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ctrl_des = _parse_ctrl_des(d.pop("CtrlDes", UNSET))

        rptacitm = cls(
            mca_id=mca_id,
            ctrl=ctrl,
            xref=xref,
            je_id=je_id,
            origin_des=origin_des,
            des=des,
            amt_due=amt_due,
            date_create=date_create,
            date_due=date_due,
            ref_other=ref_other,
            ctrl_des=ctrl_des,
        )

        return rptacitm
