from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PRACSUBSEL")


@_attrs_define
class PRACSUBSEL:
    mca_id: None | str | Unset = UNSET
    ctrl: None | str | Unset = UNSET
    xref: None | str | Unset = UNSET
    je_id: int | Unset = UNSET
    origin: int | Unset = UNSET
    ref_other: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    amt: float | Unset = UNSET
    date_disc: datetime.datetime | Unset = UNSET
    amt_disc: float | Unset = UNSET
    date_due: datetime.datetime | Unset = UNSET
    amt_due: float | Unset = UNSET
    posted: int | None | Unset = UNSET
    ctrl_name: None | str | Unset = UNSET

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

        origin = self.origin

        ref_other: None | str | Unset
        if isinstance(self.ref_other, Unset):
            ref_other = UNSET
        else:
            ref_other = self.ref_other

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        amt = self.amt

        date_disc: str | Unset = UNSET
        if not isinstance(self.date_disc, Unset):
            date_disc = self.date_disc.isoformat()

        amt_disc = self.amt_disc

        date_due: str | Unset = UNSET
        if not isinstance(self.date_due, Unset):
            date_due = self.date_due.isoformat()

        amt_due = self.amt_due

        posted: int | None | Unset
        if isinstance(self.posted, Unset):
            posted = UNSET
        else:
            posted = self.posted

        ctrl_name: None | str | Unset
        if isinstance(self.ctrl_name, Unset):
            ctrl_name = UNSET
        else:
            ctrl_name = self.ctrl_name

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
        if ref_other is not UNSET:
            field_dict["RefOther"] = ref_other
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if amt is not UNSET:
            field_dict["Amt"] = amt
        if date_disc is not UNSET:
            field_dict["DateDisc"] = date_disc
        if amt_disc is not UNSET:
            field_dict["AmtDisc"] = amt_disc
        if date_due is not UNSET:
            field_dict["DateDue"] = date_due
        if amt_due is not UNSET:
            field_dict["AmtDue"] = amt_due
        if posted is not UNSET:
            field_dict["Posted"] = posted
        if ctrl_name is not UNSET:
            field_dict["CtrlName"] = ctrl_name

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

        origin = d.pop("Origin", UNSET)

        def _parse_ref_other(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ref_other = _parse_ref_other(d.pop("RefOther", UNSET))

        _date_create = d.pop("DateCreate", UNSET)
        date_create: datetime.datetime | Unset
        if isinstance(_date_create, Unset):
            date_create = UNSET
        else:
            date_create = isoparse(_date_create)

        amt = d.pop("Amt", UNSET)

        _date_disc = d.pop("DateDisc", UNSET)
        date_disc: datetime.datetime | Unset
        if isinstance(_date_disc, Unset):
            date_disc = UNSET
        else:
            date_disc = isoparse(_date_disc)

        amt_disc = d.pop("AmtDisc", UNSET)

        _date_due = d.pop("DateDue", UNSET)
        date_due: datetime.datetime | Unset
        if isinstance(_date_due, Unset):
            date_due = UNSET
        else:
            date_due = isoparse(_date_due)

        amt_due = d.pop("AmtDue", UNSET)

        def _parse_posted(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        posted = _parse_posted(d.pop("Posted", UNSET))

        def _parse_ctrl_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ctrl_name = _parse_ctrl_name(d.pop("CtrlName", UNSET))

        pracsubsel = cls(
            mca_id=mca_id,
            ctrl=ctrl,
            xref=xref,
            je_id=je_id,
            origin=origin,
            ref_other=ref_other,
            date_create=date_create,
            amt=amt,
            date_disc=date_disc,
            amt_disc=amt_disc,
            date_due=date_due,
            amt_due=amt_due,
            posted=posted,
            ctrl_name=ctrl_name,
        )

        return pracsubsel
