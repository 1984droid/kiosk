from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTSUP")


@_attrs_define
class PTSUP:
    id: None | str | Unset = UNSET
    pt_itm_to: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    remarks: None | str | Unset = UNSET
    date_schedule: datetime.datetime | Unset = UNSET
    deplete_qty_oh: int | Unset = UNSET
    date_complete: datetime.datetime | None | Unset = UNSET
    complete: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        pt_itm_to: None | str | Unset
        if isinstance(self.pt_itm_to, Unset):
            pt_itm_to = UNSET
        else:
            pt_itm_to = self.pt_itm_to

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        remarks: None | str | Unset
        if isinstance(self.remarks, Unset):
            remarks = UNSET
        else:
            remarks = self.remarks

        date_schedule: str | Unset = UNSET
        if not isinstance(self.date_schedule, Unset):
            date_schedule = self.date_schedule.isoformat()

        deplete_qty_oh = self.deplete_qty_oh

        date_complete: None | str | Unset
        if isinstance(self.date_complete, Unset):
            date_complete = UNSET
        elif isinstance(self.date_complete, datetime.datetime):
            date_complete = self.date_complete.isoformat()
        else:
            date_complete = self.date_complete

        complete = self.complete

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if pt_itm_to is not UNSET:
            field_dict["PtItmTo"] = pt_itm_to
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if remarks is not UNSET:
            field_dict["Remarks"] = remarks
        if date_schedule is not UNSET:
            field_dict["DateSchedule"] = date_schedule
        if deplete_qty_oh is not UNSET:
            field_dict["DepleteQtyOH"] = deplete_qty_oh
        if date_complete is not UNSET:
            field_dict["DateComplete"] = date_complete
        if complete is not UNSET:
            field_dict["Complete"] = complete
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

        def _parse_pt_itm_to(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pt_itm_to = _parse_pt_itm_to(d.pop("PtItmTo", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_remarks(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        remarks = _parse_remarks(d.pop("Remarks", UNSET))

        _date_schedule = d.pop("DateSchedule", UNSET)
        date_schedule: datetime.datetime | Unset
        if isinstance(_date_schedule, Unset):
            date_schedule = UNSET
        else:
            date_schedule = isoparse(_date_schedule)

        deplete_qty_oh = d.pop("DepleteQtyOH", UNSET)

        def _parse_date_complete(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_complete_type_0 = isoparse(data)

                return date_complete_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_complete = _parse_date_complete(d.pop("DateComplete", UNSET))

        complete = d.pop("Complete", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        ptsup = cls(
            id=id,
            pt_itm_to=pt_itm_to,
            emp_id=emp_id,
            remarks=remarks,
            date_schedule=date_schedule,
            deplete_qty_oh=deplete_qty_oh,
            date_complete=date_complete,
            complete=complete,
            ts=ts,
        )

        return ptsup
