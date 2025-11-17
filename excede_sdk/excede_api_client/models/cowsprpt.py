from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COWSPRPT")


@_attrs_define
class COWSPRPT:
    id: int | Unset = UNSET
    parent_itm_id: int | Unset = UNSET
    typ: int | Unset = UNSET
    output_format: int | Unset = UNSET
    name: None | str | Unset = UNSET
    filename: None | str | Unset = UNSET
    params: None | str | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        parent_itm_id = self.parent_itm_id

        typ = self.typ

        output_format = self.output_format

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        filename: None | str | Unset
        if isinstance(self.filename, Unset):
            filename = UNSET
        else:
            filename = self.filename

        params: None | str | Unset
        if isinstance(self.params, Unset):
            params = UNSET
        else:
            params = self.params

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
        if typ is not UNSET:
            field_dict["Typ"] = typ
        if output_format is not UNSET:
            field_dict["OutputFormat"] = output_format
        if name is not UNSET:
            field_dict["Name"] = name
        if filename is not UNSET:
            field_dict["Filename"] = filename
        if params is not UNSET:
            field_dict["Params"] = params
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

        typ = d.pop("Typ", UNSET)

        output_format = d.pop("OutputFormat", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        def _parse_filename(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filename = _parse_filename(d.pop("Filename", UNSET))

        def _parse_params(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        params = _parse_params(d.pop("Params", UNSET))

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

        cowsprpt = cls(
            id=id,
            parent_itm_id=parent_itm_id,
            typ=typ,
            output_format=output_format,
            name=name,
            filename=filename,
            params=params,
            date_update=date_update,
            ts=ts,
        )

        return cowsprpt
