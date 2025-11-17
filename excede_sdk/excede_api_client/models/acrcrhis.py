from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ACRCRHIS")


@_attrs_define
class ACRCRHIS:
    id: int | Unset = UNSET
    rcr_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    je_id: int | Unset = UNSET
    date_start: datetime.datetime | Unset = UNSET
    period: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        rcr_id: None | str | Unset
        if isinstance(self.rcr_id, Unset):
            rcr_id = UNSET
        else:
            rcr_id = self.rcr_id

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        je_id = self.je_id

        date_start: str | Unset = UNSET
        if not isinstance(self.date_start, Unset):
            date_start = self.date_start.isoformat()

        period = self.period

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if rcr_id is not UNSET:
            field_dict["RcrId"] = rcr_id
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if je_id is not UNSET:
            field_dict["JeId"] = je_id
        if date_start is not UNSET:
            field_dict["DateStart"] = date_start
        if period is not UNSET:
            field_dict["Period"] = period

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

        _date_create = d.pop("DateCreate", UNSET)
        date_create: datetime.datetime | Unset
        if isinstance(_date_create, Unset):
            date_create = UNSET
        else:
            date_create = isoparse(_date_create)

        je_id = d.pop("JeId", UNSET)

        _date_start = d.pop("DateStart", UNSET)
        date_start: datetime.datetime | Unset
        if isinstance(_date_start, Unset):
            date_start = UNSET
        else:
            date_start = isoparse(_date_start)

        period = d.pop("Period", UNSET)

        acrcrhis = cls(
            id=id,
            rcr_id=rcr_id,
            date_create=date_create,
            je_id=je_id,
            date_start=date_start,
            period=period,
        )

        return acrcrhis
