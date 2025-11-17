from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ACMCASUB")


@_attrs_define
class ACMCASUB:
    id: int | Unset = UNSET
    mca_id: None | str | Unset = UNSET
    ctrl: None | str | Unset = UNSET
    xref: None | str | Unset = UNSET
    date_min: datetime.datetime | Unset = UNSET
    date_max: datetime.datetime | Unset = UNSET
    date_post_min: datetime.datetime | Unset = UNSET
    date_post_max: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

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

        date_min: str | Unset = UNSET
        if not isinstance(self.date_min, Unset):
            date_min = self.date_min.isoformat()

        date_max: str | Unset = UNSET
        if not isinstance(self.date_max, Unset):
            date_max = self.date_max.isoformat()

        date_post_min: str | Unset = UNSET
        if not isinstance(self.date_post_min, Unset):
            date_post_min = self.date_post_min.isoformat()

        date_post_max: str | Unset = UNSET
        if not isinstance(self.date_post_max, Unset):
            date_post_max = self.date_post_max.isoformat()

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if mca_id is not UNSET:
            field_dict["McaId"] = mca_id
        if ctrl is not UNSET:
            field_dict["Ctrl"] = ctrl
        if xref is not UNSET:
            field_dict["Xref"] = xref
        if date_min is not UNSET:
            field_dict["DateMin"] = date_min
        if date_max is not UNSET:
            field_dict["DateMax"] = date_max
        if date_post_min is not UNSET:
            field_dict["DatePostMin"] = date_post_min
        if date_post_max is not UNSET:
            field_dict["DatePostMax"] = date_post_max
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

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

        _date_min = d.pop("DateMin", UNSET)
        date_min: datetime.datetime | Unset
        if isinstance(_date_min, Unset):
            date_min = UNSET
        else:
            date_min = isoparse(_date_min)

        _date_max = d.pop("DateMax", UNSET)
        date_max: datetime.datetime | Unset
        if isinstance(_date_max, Unset):
            date_max = UNSET
        else:
            date_max = isoparse(_date_max)

        _date_post_min = d.pop("DatePostMin", UNSET)
        date_post_min: datetime.datetime | Unset
        if isinstance(_date_post_min, Unset):
            date_post_min = UNSET
        else:
            date_post_min = isoparse(_date_post_min)

        _date_post_max = d.pop("DatePostMax", UNSET)
        date_post_max: datetime.datetime | Unset
        if isinstance(_date_post_max, Unset):
            date_post_max = UNSET
        else:
            date_post_max = isoparse(_date_post_max)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        acmcasub = cls(
            id=id,
            mca_id=mca_id,
            ctrl=ctrl,
            xref=xref,
            date_min=date_min,
            date_max=date_max,
            date_post_min=date_post_min,
            date_post_max=date_post_max,
            ts=ts,
        )

        return acmcasub
