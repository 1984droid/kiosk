from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="SVLBR")


@_attrs_define
class SVLBR:
    id: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    hrs_flat: float | Unset = UNSET
    use_hrs_flat: int | Unset = UNSET
    inc_productivity: int | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    lbr_misc_1: None | str | Unset = UNSET
    lbr_misc_2: None | str | Unset = UNSET
    lbr_misc_3: None | str | Unset = UNSET
    lbr_misc_4: None | str | Unset = UNSET
    lbr_misc_5: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        hrs_flat = self.hrs_flat

        use_hrs_flat = self.use_hrs_flat

        inc_productivity = self.inc_productivity

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        lbr_misc_1: None | str | Unset
        if isinstance(self.lbr_misc_1, Unset):
            lbr_misc_1 = UNSET
        else:
            lbr_misc_1 = self.lbr_misc_1

        lbr_misc_2: None | str | Unset
        if isinstance(self.lbr_misc_2, Unset):
            lbr_misc_2 = UNSET
        else:
            lbr_misc_2 = self.lbr_misc_2

        lbr_misc_3: None | str | Unset
        if isinstance(self.lbr_misc_3, Unset):
            lbr_misc_3 = UNSET
        else:
            lbr_misc_3 = self.lbr_misc_3

        lbr_misc_4: None | str | Unset
        if isinstance(self.lbr_misc_4, Unset):
            lbr_misc_4 = UNSET
        else:
            lbr_misc_4 = self.lbr_misc_4

        lbr_misc_5: None | str | Unset
        if isinstance(self.lbr_misc_5, Unset):
            lbr_misc_5 = UNSET
        else:
            lbr_misc_5 = self.lbr_misc_5

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if des is not UNSET:
            field_dict["Des"] = des
        if hrs_flat is not UNSET:
            field_dict["HrsFlat"] = hrs_flat
        if use_hrs_flat is not UNSET:
            field_dict["UseHrsFlat"] = use_hrs_flat
        if inc_productivity is not UNSET:
            field_dict["IncProductivity"] = inc_productivity
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if lbr_misc_1 is not UNSET:
            field_dict["LbrMisc1"] = lbr_misc_1
        if lbr_misc_2 is not UNSET:
            field_dict["LbrMisc2"] = lbr_misc_2
        if lbr_misc_3 is not UNSET:
            field_dict["LbrMisc3"] = lbr_misc_3
        if lbr_misc_4 is not UNSET:
            field_dict["LbrMisc4"] = lbr_misc_4
        if lbr_misc_5 is not UNSET:
            field_dict["LbrMisc5"] = lbr_misc_5
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("Id", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        hrs_flat = d.pop("HrsFlat", UNSET)

        use_hrs_flat = d.pop("UseHrsFlat", UNSET)

        inc_productivity = d.pop("IncProductivity", UNSET)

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

        def _parse_lbr_misc_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lbr_misc_1 = _parse_lbr_misc_1(d.pop("LbrMisc1", UNSET))

        def _parse_lbr_misc_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lbr_misc_2 = _parse_lbr_misc_2(d.pop("LbrMisc2", UNSET))

        def _parse_lbr_misc_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lbr_misc_3 = _parse_lbr_misc_3(d.pop("LbrMisc3", UNSET))

        def _parse_lbr_misc_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lbr_misc_4 = _parse_lbr_misc_4(d.pop("LbrMisc4", UNSET))

        def _parse_lbr_misc_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lbr_misc_5 = _parse_lbr_misc_5(d.pop("LbrMisc5", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        svlbr = cls(
            id=id,
            des=des,
            hrs_flat=hrs_flat,
            use_hrs_flat=use_hrs_flat,
            inc_productivity=inc_productivity,
            date_create=date_create,
            date_update=date_update,
            lbr_misc_1=lbr_misc_1,
            lbr_misc_2=lbr_misc_2,
            lbr_misc_3=lbr_misc_3,
            lbr_misc_4=lbr_misc_4,
            lbr_misc_5=lbr_misc_5,
            ts=ts,
        )

        return svlbr
