from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="SVSLSFLW")


@_attrs_define
class SVSLSFLW:
    id: int | Unset = UNSET
    sls_id: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_due: datetime.datetime | Unset = UNSET
    disposition: int | Unset = UNSET
    date_complete: datetime.datetime | None | Unset = UNSET
    complete: int | Unset = UNSET
    notes: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        sls_id: None | str | Unset
        if isinstance(self.sls_id, Unset):
            sls_id = UNSET
        else:
            sls_id = self.sls_id

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        date_due: str | Unset = UNSET
        if not isinstance(self.date_due, Unset):
            date_due = self.date_due.isoformat()

        disposition = self.disposition

        date_complete: None | str | Unset
        if isinstance(self.date_complete, Unset):
            date_complete = UNSET
        elif isinstance(self.date_complete, datetime.datetime):
            date_complete = self.date_complete.isoformat()
        else:
            date_complete = self.date_complete

        complete = self.complete

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if sls_id is not UNSET:
            field_dict["SlsId"] = sls_id
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if date_due is not UNSET:
            field_dict["DateDue"] = date_due
        if disposition is not UNSET:
            field_dict["Disposition"] = disposition
        if date_complete is not UNSET:
            field_dict["DateComplete"] = date_complete
        if complete is not UNSET:
            field_dict["Complete"] = complete
        if notes is not UNSET:
            field_dict["Notes"] = notes
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_sls_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_id = _parse_sls_id(d.pop("SlsId", UNSET))

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        _date_due = d.pop("DateDue", UNSET)
        date_due: datetime.datetime | Unset
        if isinstance(_date_due, Unset):
            date_due = UNSET
        else:
            date_due = isoparse(_date_due)

        disposition = d.pop("Disposition", UNSET)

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

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("Notes", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        svslsflw = cls(
            id=id,
            sls_id=sls_id,
            cus_id=cus_id,
            emp_id=emp_id,
            date_due=date_due,
            disposition=disposition,
            date_complete=date_complete,
            complete=complete,
            notes=notes,
            ts=ts,
        )

        return svslsflw
