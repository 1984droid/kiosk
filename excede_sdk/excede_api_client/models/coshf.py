from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COSHF")


@_attrs_define
class COSHF:
    id: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    mins_grace: int | Unset = UNSET
    hrs_overtime: int | Unset = UNSET
    hrs_doubletime: int | Unset = UNSET
    hrs_in_work_week: int | Unset = UNSET
    day_of_work_week: int | Unset = UNSET
    time_start_sun: datetime.datetime | Unset = UNSET
    time_end_sun: datetime.datetime | Unset = UNSET
    time_start_mon: datetime.datetime | Unset = UNSET
    time_end_mon: datetime.datetime | Unset = UNSET
    time_start_tue: datetime.datetime | Unset = UNSET
    time_end_tue: datetime.datetime | Unset = UNSET
    time_start_wed: datetime.datetime | Unset = UNSET
    time_end_wed: datetime.datetime | Unset = UNSET
    time_start_thu: datetime.datetime | Unset = UNSET
    time_end_thu: datetime.datetime | Unset = UNSET
    time_start_fri: datetime.datetime | Unset = UNSET
    time_end_fri: datetime.datetime | Unset = UNSET
    time_start_sat: datetime.datetime | Unset = UNSET
    time_end_sat: datetime.datetime | Unset = UNSET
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

        mins_grace = self.mins_grace

        hrs_overtime = self.hrs_overtime

        hrs_doubletime = self.hrs_doubletime

        hrs_in_work_week = self.hrs_in_work_week

        day_of_work_week = self.day_of_work_week

        time_start_sun: str | Unset = UNSET
        if not isinstance(self.time_start_sun, Unset):
            time_start_sun = self.time_start_sun.isoformat()

        time_end_sun: str | Unset = UNSET
        if not isinstance(self.time_end_sun, Unset):
            time_end_sun = self.time_end_sun.isoformat()

        time_start_mon: str | Unset = UNSET
        if not isinstance(self.time_start_mon, Unset):
            time_start_mon = self.time_start_mon.isoformat()

        time_end_mon: str | Unset = UNSET
        if not isinstance(self.time_end_mon, Unset):
            time_end_mon = self.time_end_mon.isoformat()

        time_start_tue: str | Unset = UNSET
        if not isinstance(self.time_start_tue, Unset):
            time_start_tue = self.time_start_tue.isoformat()

        time_end_tue: str | Unset = UNSET
        if not isinstance(self.time_end_tue, Unset):
            time_end_tue = self.time_end_tue.isoformat()

        time_start_wed: str | Unset = UNSET
        if not isinstance(self.time_start_wed, Unset):
            time_start_wed = self.time_start_wed.isoformat()

        time_end_wed: str | Unset = UNSET
        if not isinstance(self.time_end_wed, Unset):
            time_end_wed = self.time_end_wed.isoformat()

        time_start_thu: str | Unset = UNSET
        if not isinstance(self.time_start_thu, Unset):
            time_start_thu = self.time_start_thu.isoformat()

        time_end_thu: str | Unset = UNSET
        if not isinstance(self.time_end_thu, Unset):
            time_end_thu = self.time_end_thu.isoformat()

        time_start_fri: str | Unset = UNSET
        if not isinstance(self.time_start_fri, Unset):
            time_start_fri = self.time_start_fri.isoformat()

        time_end_fri: str | Unset = UNSET
        if not isinstance(self.time_end_fri, Unset):
            time_end_fri = self.time_end_fri.isoformat()

        time_start_sat: str | Unset = UNSET
        if not isinstance(self.time_start_sat, Unset):
            time_start_sat = self.time_start_sat.isoformat()

        time_end_sat: str | Unset = UNSET
        if not isinstance(self.time_end_sat, Unset):
            time_end_sat = self.time_end_sat.isoformat()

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
        if mins_grace is not UNSET:
            field_dict["MinsGrace"] = mins_grace
        if hrs_overtime is not UNSET:
            field_dict["HrsOvertime"] = hrs_overtime
        if hrs_doubletime is not UNSET:
            field_dict["HrsDoubletime"] = hrs_doubletime
        if hrs_in_work_week is not UNSET:
            field_dict["HrsInWorkWeek"] = hrs_in_work_week
        if day_of_work_week is not UNSET:
            field_dict["DayOfWorkWeek"] = day_of_work_week
        if time_start_sun is not UNSET:
            field_dict["TimeStartSun"] = time_start_sun
        if time_end_sun is not UNSET:
            field_dict["TimeEndSun"] = time_end_sun
        if time_start_mon is not UNSET:
            field_dict["TimeStartMon"] = time_start_mon
        if time_end_mon is not UNSET:
            field_dict["TimeEndMon"] = time_end_mon
        if time_start_tue is not UNSET:
            field_dict["TimeStartTue"] = time_start_tue
        if time_end_tue is not UNSET:
            field_dict["TimeEndTue"] = time_end_tue
        if time_start_wed is not UNSET:
            field_dict["TimeStartWed"] = time_start_wed
        if time_end_wed is not UNSET:
            field_dict["TimeEndWed"] = time_end_wed
        if time_start_thu is not UNSET:
            field_dict["TimeStartThu"] = time_start_thu
        if time_end_thu is not UNSET:
            field_dict["TimeEndThu"] = time_end_thu
        if time_start_fri is not UNSET:
            field_dict["TimeStartFri"] = time_start_fri
        if time_end_fri is not UNSET:
            field_dict["TimeEndFri"] = time_end_fri
        if time_start_sat is not UNSET:
            field_dict["TimeStartSat"] = time_start_sat
        if time_end_sat is not UNSET:
            field_dict["TimeEndSat"] = time_end_sat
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

        mins_grace = d.pop("MinsGrace", UNSET)

        hrs_overtime = d.pop("HrsOvertime", UNSET)

        hrs_doubletime = d.pop("HrsDoubletime", UNSET)

        hrs_in_work_week = d.pop("HrsInWorkWeek", UNSET)

        day_of_work_week = d.pop("DayOfWorkWeek", UNSET)

        _time_start_sun = d.pop("TimeStartSun", UNSET)
        time_start_sun: datetime.datetime | Unset
        if isinstance(_time_start_sun, Unset):
            time_start_sun = UNSET
        else:
            time_start_sun = isoparse(_time_start_sun)

        _time_end_sun = d.pop("TimeEndSun", UNSET)
        time_end_sun: datetime.datetime | Unset
        if isinstance(_time_end_sun, Unset):
            time_end_sun = UNSET
        else:
            time_end_sun = isoparse(_time_end_sun)

        _time_start_mon = d.pop("TimeStartMon", UNSET)
        time_start_mon: datetime.datetime | Unset
        if isinstance(_time_start_mon, Unset):
            time_start_mon = UNSET
        else:
            time_start_mon = isoparse(_time_start_mon)

        _time_end_mon = d.pop("TimeEndMon", UNSET)
        time_end_mon: datetime.datetime | Unset
        if isinstance(_time_end_mon, Unset):
            time_end_mon = UNSET
        else:
            time_end_mon = isoparse(_time_end_mon)

        _time_start_tue = d.pop("TimeStartTue", UNSET)
        time_start_tue: datetime.datetime | Unset
        if isinstance(_time_start_tue, Unset):
            time_start_tue = UNSET
        else:
            time_start_tue = isoparse(_time_start_tue)

        _time_end_tue = d.pop("TimeEndTue", UNSET)
        time_end_tue: datetime.datetime | Unset
        if isinstance(_time_end_tue, Unset):
            time_end_tue = UNSET
        else:
            time_end_tue = isoparse(_time_end_tue)

        _time_start_wed = d.pop("TimeStartWed", UNSET)
        time_start_wed: datetime.datetime | Unset
        if isinstance(_time_start_wed, Unset):
            time_start_wed = UNSET
        else:
            time_start_wed = isoparse(_time_start_wed)

        _time_end_wed = d.pop("TimeEndWed", UNSET)
        time_end_wed: datetime.datetime | Unset
        if isinstance(_time_end_wed, Unset):
            time_end_wed = UNSET
        else:
            time_end_wed = isoparse(_time_end_wed)

        _time_start_thu = d.pop("TimeStartThu", UNSET)
        time_start_thu: datetime.datetime | Unset
        if isinstance(_time_start_thu, Unset):
            time_start_thu = UNSET
        else:
            time_start_thu = isoparse(_time_start_thu)

        _time_end_thu = d.pop("TimeEndThu", UNSET)
        time_end_thu: datetime.datetime | Unset
        if isinstance(_time_end_thu, Unset):
            time_end_thu = UNSET
        else:
            time_end_thu = isoparse(_time_end_thu)

        _time_start_fri = d.pop("TimeStartFri", UNSET)
        time_start_fri: datetime.datetime | Unset
        if isinstance(_time_start_fri, Unset):
            time_start_fri = UNSET
        else:
            time_start_fri = isoparse(_time_start_fri)

        _time_end_fri = d.pop("TimeEndFri", UNSET)
        time_end_fri: datetime.datetime | Unset
        if isinstance(_time_end_fri, Unset):
            time_end_fri = UNSET
        else:
            time_end_fri = isoparse(_time_end_fri)

        _time_start_sat = d.pop("TimeStartSat", UNSET)
        time_start_sat: datetime.datetime | Unset
        if isinstance(_time_start_sat, Unset):
            time_start_sat = UNSET
        else:
            time_start_sat = isoparse(_time_start_sat)

        _time_end_sat = d.pop("TimeEndSat", UNSET)
        time_end_sat: datetime.datetime | Unset
        if isinstance(_time_end_sat, Unset):
            time_end_sat = UNSET
        else:
            time_end_sat = isoparse(_time_end_sat)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        coshf = cls(
            id=id,
            des=des,
            mins_grace=mins_grace,
            hrs_overtime=hrs_overtime,
            hrs_doubletime=hrs_doubletime,
            hrs_in_work_week=hrs_in_work_week,
            day_of_work_week=day_of_work_week,
            time_start_sun=time_start_sun,
            time_end_sun=time_end_sun,
            time_start_mon=time_start_mon,
            time_end_mon=time_end_mon,
            time_start_tue=time_start_tue,
            time_end_tue=time_end_tue,
            time_start_wed=time_start_wed,
            time_end_wed=time_end_wed,
            time_start_thu=time_start_thu,
            time_end_thu=time_end_thu,
            time_start_fri=time_start_fri,
            time_end_fri=time_end_fri,
            time_start_sat=time_start_sat,
            time_end_sat=time_end_sat,
            ts=ts,
        )

        return coshf
