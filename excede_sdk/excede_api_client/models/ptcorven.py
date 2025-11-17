from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTCORVEN")


@_attrs_define
class PTCORVEN:
    id: int | Unset = UNSET
    offset_itm_id: int | Unset = UNSET
    prt_id: None | str | Unset = UNSET
    ven_id: None | str | Unset = UNSET
    xref: None | str | Unset = UNSET
    receive_ref: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    returnable: int | Unset = UNSET
    amt_cost: float | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        offset_itm_id = self.offset_itm_id

        prt_id: None | str | Unset
        if isinstance(self.prt_id, Unset):
            prt_id = UNSET
        else:
            prt_id = self.prt_id

        ven_id: None | str | Unset
        if isinstance(self.ven_id, Unset):
            ven_id = UNSET
        else:
            ven_id = self.ven_id

        xref: None | str | Unset
        if isinstance(self.xref, Unset):
            xref = UNSET
        else:
            xref = self.xref

        receive_ref: None | str | Unset
        if isinstance(self.receive_ref, Unset):
            receive_ref = UNSET
        else:
            receive_ref = self.receive_ref

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        returnable = self.returnable

        amt_cost = self.amt_cost

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if offset_itm_id is not UNSET:
            field_dict["OffsetItmId"] = offset_itm_id
        if prt_id is not UNSET:
            field_dict["PrtId"] = prt_id
        if ven_id is not UNSET:
            field_dict["VenId"] = ven_id
        if xref is not UNSET:
            field_dict["Xref"] = xref
        if receive_ref is not UNSET:
            field_dict["ReceiveRef"] = receive_ref
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if returnable is not UNSET:
            field_dict["Returnable"] = returnable
        if amt_cost is not UNSET:
            field_dict["AmtCost"] = amt_cost
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        offset_itm_id = d.pop("OffsetItmId", UNSET)

        def _parse_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_id = _parse_prt_id(d.pop("PrtId", UNSET))

        def _parse_ven_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_id = _parse_ven_id(d.pop("VenId", UNSET))

        def _parse_xref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        xref = _parse_xref(d.pop("Xref", UNSET))

        def _parse_receive_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receive_ref = _parse_receive_ref(d.pop("ReceiveRef", UNSET))

        _date_create = d.pop("DateCreate", UNSET)
        date_create: datetime.datetime | Unset
        if isinstance(_date_create, Unset):
            date_create = UNSET
        else:
            date_create = isoparse(_date_create)

        returnable = d.pop("Returnable", UNSET)

        amt_cost = d.pop("AmtCost", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        ptcorven = cls(
            id=id,
            offset_itm_id=offset_itm_id,
            prt_id=prt_id,
            ven_id=ven_id,
            xref=xref,
            receive_ref=receive_ref,
            date_create=date_create,
            returnable=returnable,
            amt_cost=amt_cost,
            ts=ts,
        )

        return ptcorven
