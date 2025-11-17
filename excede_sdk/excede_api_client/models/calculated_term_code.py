from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="CalculatedTermCode")


@_attrs_define
class CalculatedTermCode:
    trm_id: None | str | Unset = UNSET
    amt: float | Unset = UNSET
    date: datetime.datetime | Unset = UNSET
    date_due: datetime.datetime | None | Unset = UNSET
    date_disc: datetime.datetime | None | Unset = UNSET
    amt_disc: float | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        trm_id: None | str | Unset
        if isinstance(self.trm_id, Unset):
            trm_id = UNSET
        else:
            trm_id = self.trm_id

        amt = self.amt

        date: str | Unset = UNSET
        if not isinstance(self.date, Unset):
            date = self.date.isoformat()

        date_due: None | str | Unset
        if isinstance(self.date_due, Unset):
            date_due = UNSET
        elif isinstance(self.date_due, datetime.datetime):
            date_due = self.date_due.isoformat()
        else:
            date_due = self.date_due

        date_disc: None | str | Unset
        if isinstance(self.date_disc, Unset):
            date_disc = UNSET
        elif isinstance(self.date_disc, datetime.datetime):
            date_disc = self.date_disc.isoformat()
        else:
            date_disc = self.date_disc

        amt_disc: float | None | Unset
        if isinstance(self.amt_disc, Unset):
            amt_disc = UNSET
        else:
            amt_disc = self.amt_disc

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if trm_id is not UNSET:
            field_dict["TrmId"] = trm_id
        if amt is not UNSET:
            field_dict["Amt"] = amt
        if date is not UNSET:
            field_dict["Date"] = date
        if date_due is not UNSET:
            field_dict["DateDue"] = date_due
        if date_disc is not UNSET:
            field_dict["DateDisc"] = date_disc
        if amt_disc is not UNSET:
            field_dict["AmtDisc"] = amt_disc

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_trm_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trm_id = _parse_trm_id(d.pop("TrmId", UNSET))

        amt = d.pop("Amt", UNSET)

        _date = d.pop("Date", UNSET)
        date: datetime.datetime | Unset
        if isinstance(_date, Unset):
            date = UNSET
        else:
            date = isoparse(_date)

        def _parse_date_due(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_due_type_0 = isoparse(data)

                return date_due_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_due = _parse_date_due(d.pop("DateDue", UNSET))

        def _parse_date_disc(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_disc_type_0 = isoparse(data)

                return date_disc_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_disc = _parse_date_disc(d.pop("DateDisc", UNSET))

        def _parse_amt_disc(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_disc = _parse_amt_disc(d.pop("AmtDisc", UNSET))

        calculated_term_code = cls(
            trm_id=trm_id,
            amt=amt,
            date=date,
            date_due=date_due,
            date_disc=date_disc,
            amt_disc=amt_disc,
        )

        return calculated_term_code
