from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COEMPLBR")


@_attrs_define
class COEMPLBR:
    id: int | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    parent_itm_id: int | Unset = UNSET
    itm_typ: int | Unset = UNSET
    des: None | str | Unset = UNSET
    reason: None | str | Unset = UNSET
    date_start: datetime.datetime | Unset = UNSET
    date_end: datetime.datetime | None | Unset = UNSET
    mins_elapsed: int | Unset = UNSET
    hrs_typ: int | Unset = UNSET
    amt_cost_hrs: float | Unset = UNSET
    update_emp_id: None | str | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        parent_itm_id = self.parent_itm_id

        itm_typ = self.itm_typ

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        date_start: str | Unset = UNSET
        if not isinstance(self.date_start, Unset):
            date_start = self.date_start.isoformat()

        date_end: None | str | Unset
        if isinstance(self.date_end, Unset):
            date_end = UNSET
        elif isinstance(self.date_end, datetime.datetime):
            date_end = self.date_end.isoformat()
        else:
            date_end = self.date_end

        mins_elapsed = self.mins_elapsed

        hrs_typ = self.hrs_typ

        amt_cost_hrs = self.amt_cost_hrs

        update_emp_id: None | str | Unset
        if isinstance(self.update_emp_id, Unset):
            update_emp_id = UNSET
        else:
            update_emp_id = self.update_emp_id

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
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if parent_itm_id is not UNSET:
            field_dict["ParentItmId"] = parent_itm_id
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if des is not UNSET:
            field_dict["Des"] = des
        if reason is not UNSET:
            field_dict["Reason"] = reason
        if date_start is not UNSET:
            field_dict["DateStart"] = date_start
        if date_end is not UNSET:
            field_dict["DateEnd"] = date_end
        if mins_elapsed is not UNSET:
            field_dict["MinsElapsed"] = mins_elapsed
        if hrs_typ is not UNSET:
            field_dict["HrsTyp"] = hrs_typ
        if amt_cost_hrs is not UNSET:
            field_dict["AmtCostHrs"] = amt_cost_hrs
        if update_emp_id is not UNSET:
            field_dict["UpdateEmpId"] = update_emp_id
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        parent_itm_id = d.pop("ParentItmId", UNSET)

        itm_typ = d.pop("ItmTyp", UNSET)

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("Reason", UNSET))

        _date_start = d.pop("DateStart", UNSET)
        date_start: datetime.datetime | Unset
        if isinstance(_date_start, Unset):
            date_start = UNSET
        else:
            date_start = isoparse(_date_start)

        def _parse_date_end(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_end_type_0 = isoparse(data)

                return date_end_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_end = _parse_date_end(d.pop("DateEnd", UNSET))

        mins_elapsed = d.pop("MinsElapsed", UNSET)

        hrs_typ = d.pop("HrsTyp", UNSET)

        amt_cost_hrs = d.pop("AmtCostHrs", UNSET)

        def _parse_update_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        update_emp_id = _parse_update_emp_id(d.pop("UpdateEmpId", UNSET))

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

        coemplbr = cls(
            id=id,
            emp_id=emp_id,
            parent_itm_id=parent_itm_id,
            itm_typ=itm_typ,
            des=des,
            reason=reason,
            date_start=date_start,
            date_end=date_end,
            mins_elapsed=mins_elapsed,
            hrs_typ=hrs_typ,
            amt_cost_hrs=amt_cost_hrs,
            update_emp_id=update_emp_id,
            date_update=date_update,
            ts=ts,
        )

        return coemplbr
