from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="VHVINJOB")


@_attrs_define
class VHVINJOB:
    unt_id: None | str | Unset = UNSET
    job_id: None | str | Unset = UNSET
    parent_job_id: None | str | Unset = UNSET
    emp_id_lbr: None | str | Unset = UNSET
    date_last: datetime.datetime | Unset = UNSET
    date_next: datetime.datetime | Unset = UNSET
    odom_last: int | Unset = UNSET
    odom_next: int | Unset = UNSET
    and_or: int | Unset = UNSET
    typ: None | str | Unset = UNSET
    map_typ: int | Unset = UNSET
    reason: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        job_id: None | str | Unset
        if isinstance(self.job_id, Unset):
            job_id = UNSET
        else:
            job_id = self.job_id

        parent_job_id: None | str | Unset
        if isinstance(self.parent_job_id, Unset):
            parent_job_id = UNSET
        else:
            parent_job_id = self.parent_job_id

        emp_id_lbr: None | str | Unset
        if isinstance(self.emp_id_lbr, Unset):
            emp_id_lbr = UNSET
        else:
            emp_id_lbr = self.emp_id_lbr

        date_last: str | Unset = UNSET
        if not isinstance(self.date_last, Unset):
            date_last = self.date_last.isoformat()

        date_next: str | Unset = UNSET
        if not isinstance(self.date_next, Unset):
            date_next = self.date_next.isoformat()

        odom_last = self.odom_last

        odom_next = self.odom_next

        and_or = self.and_or

        typ: None | str | Unset
        if isinstance(self.typ, Unset):
            typ = UNSET
        else:
            typ = self.typ

        map_typ = self.map_typ

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if job_id is not UNSET:
            field_dict["JobId"] = job_id
        if parent_job_id is not UNSET:
            field_dict["ParentJobId"] = parent_job_id
        if emp_id_lbr is not UNSET:
            field_dict["EmpIdLbr"] = emp_id_lbr
        if date_last is not UNSET:
            field_dict["DateLast"] = date_last
        if date_next is not UNSET:
            field_dict["DateNext"] = date_next
        if odom_last is not UNSET:
            field_dict["OdomLast"] = odom_last
        if odom_next is not UNSET:
            field_dict["OdomNext"] = odom_next
        if and_or is not UNSET:
            field_dict["AndOr"] = and_or
        if typ is not UNSET:
            field_dict["Typ"] = typ
        if map_typ is not UNSET:
            field_dict["MapTyp"] = map_typ
        if reason is not UNSET:
            field_dict["Reason"] = reason
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id = _parse_unt_id(d.pop("UntId", UNSET))

        def _parse_job_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        job_id = _parse_job_id(d.pop("JobId", UNSET))

        def _parse_parent_job_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        parent_job_id = _parse_parent_job_id(d.pop("ParentJobId", UNSET))

        def _parse_emp_id_lbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_lbr = _parse_emp_id_lbr(d.pop("EmpIdLbr", UNSET))

        _date_last = d.pop("DateLast", UNSET)
        date_last: datetime.datetime | Unset
        if isinstance(_date_last, Unset):
            date_last = UNSET
        else:
            date_last = isoparse(_date_last)

        _date_next = d.pop("DateNext", UNSET)
        date_next: datetime.datetime | Unset
        if isinstance(_date_next, Unset):
            date_next = UNSET
        else:
            date_next = isoparse(_date_next)

        odom_last = d.pop("OdomLast", UNSET)

        odom_next = d.pop("OdomNext", UNSET)

        and_or = d.pop("AndOr", UNSET)

        def _parse_typ(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        typ = _parse_typ(d.pop("Typ", UNSET))

        map_typ = d.pop("MapTyp", UNSET)

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("Reason", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        vhvinjob = cls(
            unt_id=unt_id,
            job_id=job_id,
            parent_job_id=parent_job_id,
            emp_id_lbr=emp_id_lbr,
            date_last=date_last,
            date_next=date_next,
            odom_last=odom_last,
            odom_next=odom_next,
            and_or=and_or,
            typ=typ,
            map_typ=map_typ,
            reason=reason,
            ts=ts,
        )

        return vhvinjob
