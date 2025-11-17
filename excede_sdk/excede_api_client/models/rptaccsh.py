from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="RPTACCSH")


@_attrs_define
class RPTACCSH:
    mca_id: None | str | Unset = UNSET
    ctrl: None | str | Unset = UNSET
    xref: None | str | Unset = UNSET
    je_id: int | Unset = UNSET
    origin: None | str | Unset = UNSET
    ref_other: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_due: datetime.datetime | Unset = UNSET
    amt_due: float | Unset = UNSET
    amt_orig: float | Unset = UNSET
    amt_diff: float | Unset = UNSET
    name: None | str | Unset = UNSET
    trm_id: None | str | Unset = UNSET
    trm_name: None | str | Unset = UNSET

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

        ref_other: None | str | Unset
        if isinstance(self.ref_other, Unset):
            ref_other = UNSET
        else:
            ref_other = self.ref_other

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_due: str | Unset = UNSET
        if not isinstance(self.date_due, Unset):
            date_due = self.date_due.isoformat()

        amt_due = self.amt_due

        amt_orig = self.amt_orig

        amt_diff = self.amt_diff

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        trm_id: None | str | Unset
        if isinstance(self.trm_id, Unset):
            trm_id = UNSET
        else:
            trm_id = self.trm_id

        trm_name: None | str | Unset
        if isinstance(self.trm_name, Unset):
            trm_name = UNSET
        else:
            trm_name = self.trm_name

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
        if date_due is not UNSET:
            field_dict["DateDue"] = date_due
        if amt_due is not UNSET:
            field_dict["AmtDue"] = amt_due
        if amt_orig is not UNSET:
            field_dict["AmtOrig"] = amt_orig
        if amt_diff is not UNSET:
            field_dict["AmtDiff"] = amt_diff
        if name is not UNSET:
            field_dict["Name"] = name
        if trm_id is not UNSET:
            field_dict["TrmId"] = trm_id
        if trm_name is not UNSET:
            field_dict["TrmName"] = trm_name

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

        _date_due = d.pop("DateDue", UNSET)
        date_due: datetime.datetime | Unset
        if isinstance(_date_due, Unset):
            date_due = UNSET
        else:
            date_due = isoparse(_date_due)

        amt_due = d.pop("AmtDue", UNSET)

        amt_orig = d.pop("AmtOrig", UNSET)

        amt_diff = d.pop("AmtDiff", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        def _parse_trm_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trm_id = _parse_trm_id(d.pop("TrmId", UNSET))

        def _parse_trm_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trm_name = _parse_trm_name(d.pop("TrmName", UNSET))

        rptaccsh = cls(
            mca_id=mca_id,
            ctrl=ctrl,
            xref=xref,
            je_id=je_id,
            origin=origin,
            ref_other=ref_other,
            date_create=date_create,
            date_due=date_due,
            amt_due=amt_due,
            amt_orig=amt_orig,
            amt_diff=amt_diff,
            name=name,
            trm_id=trm_id,
            trm_name=trm_name,
        )

        return rptaccsh
