from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="SVJOBVIN")


@_attrs_define
class SVJOBVIN:
    id: int | Unset = UNSET
    job_id: None | str | Unset = UNSET
    vin: None | str | Unset = UNSET
    typ_id: None | str | Unset = UNSET
    count_items: int | Unset = UNSET
    hrs_flat: float | Unset = UNSET
    amt_total: float | Unset = UNSET
    auto_total: int | Unset = UNSET
    pct_parts: int | Unset = UNSET
    pct_labor: int | Unset = UNSET
    pct_sublet: int | Unset = UNSET
    pct_misc: int | Unset = UNSET
    use_pct: int | Unset = UNSET
    use_schedule: int | Unset = UNSET
    days: int | Unset = UNSET
    map_typ: int | Unset = UNSET
    meter: int | Unset = UNSET
    and_or: int | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        job_id: None | str | Unset
        if isinstance(self.job_id, Unset):
            job_id = UNSET
        else:
            job_id = self.job_id

        vin: None | str | Unset
        if isinstance(self.vin, Unset):
            vin = UNSET
        else:
            vin = self.vin

        typ_id: None | str | Unset
        if isinstance(self.typ_id, Unset):
            typ_id = UNSET
        else:
            typ_id = self.typ_id

        count_items = self.count_items

        hrs_flat = self.hrs_flat

        amt_total = self.amt_total

        auto_total = self.auto_total

        pct_parts = self.pct_parts

        pct_labor = self.pct_labor

        pct_sublet = self.pct_sublet

        pct_misc = self.pct_misc

        use_pct = self.use_pct

        use_schedule = self.use_schedule

        days = self.days

        map_typ = self.map_typ

        meter = self.meter

        and_or = self.and_or

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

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
        if job_id is not UNSET:
            field_dict["JobId"] = job_id
        if vin is not UNSET:
            field_dict["Vin"] = vin
        if typ_id is not UNSET:
            field_dict["TypId"] = typ_id
        if count_items is not UNSET:
            field_dict["CountItems"] = count_items
        if hrs_flat is not UNSET:
            field_dict["HrsFlat"] = hrs_flat
        if amt_total is not UNSET:
            field_dict["AmtTotal"] = amt_total
        if auto_total is not UNSET:
            field_dict["AutoTotal"] = auto_total
        if pct_parts is not UNSET:
            field_dict["PctParts"] = pct_parts
        if pct_labor is not UNSET:
            field_dict["PctLabor"] = pct_labor
        if pct_sublet is not UNSET:
            field_dict["PctSublet"] = pct_sublet
        if pct_misc is not UNSET:
            field_dict["PctMisc"] = pct_misc
        if use_pct is not UNSET:
            field_dict["UsePct"] = use_pct
        if use_schedule is not UNSET:
            field_dict["UseSchedule"] = use_schedule
        if days is not UNSET:
            field_dict["Days"] = days
        if map_typ is not UNSET:
            field_dict["MapTyp"] = map_typ
        if meter is not UNSET:
            field_dict["Meter"] = meter
        if and_or is not UNSET:
            field_dict["AndOr"] = and_or
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_job_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        job_id = _parse_job_id(d.pop("JobId", UNSET))

        def _parse_vin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vin = _parse_vin(d.pop("Vin", UNSET))

        def _parse_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        typ_id = _parse_typ_id(d.pop("TypId", UNSET))

        count_items = d.pop("CountItems", UNSET)

        hrs_flat = d.pop("HrsFlat", UNSET)

        amt_total = d.pop("AmtTotal", UNSET)

        auto_total = d.pop("AutoTotal", UNSET)

        pct_parts = d.pop("PctParts", UNSET)

        pct_labor = d.pop("PctLabor", UNSET)

        pct_sublet = d.pop("PctSublet", UNSET)

        pct_misc = d.pop("PctMisc", UNSET)

        use_pct = d.pop("UsePct", UNSET)

        use_schedule = d.pop("UseSchedule", UNSET)

        days = d.pop("Days", UNSET)

        map_typ = d.pop("MapTyp", UNSET)

        meter = d.pop("Meter", UNSET)

        and_or = d.pop("AndOr", UNSET)

        _date_create = d.pop("DateCreate", UNSET)
        date_create: datetime.datetime | Unset
        if isinstance(_date_create, Unset):
            date_create = UNSET
        else:
            date_create = isoparse(_date_create)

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

        svjobvin = cls(
            id=id,
            job_id=job_id,
            vin=vin,
            typ_id=typ_id,
            count_items=count_items,
            hrs_flat=hrs_flat,
            amt_total=amt_total,
            auto_total=auto_total,
            pct_parts=pct_parts,
            pct_labor=pct_labor,
            pct_sublet=pct_sublet,
            pct_misc=pct_misc,
            use_pct=use_pct,
            use_schedule=use_schedule,
            days=days,
            map_typ=map_typ,
            meter=meter,
            and_or=and_or,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return svjobvin
