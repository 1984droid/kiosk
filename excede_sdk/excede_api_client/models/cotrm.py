from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="COTRM")


@_attrs_define
class COTRM:
    id: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    typ: int | Unset = UNSET
    usability: int | Unset = UNSET
    due: int | Unset = UNSET
    disc: int | Unset = UNSET
    pct_disc: float | Unset = UNSET
    cr_limit_auth: int | Unset = UNSET
    inactive: int | Unset = UNSET
    cur_exch: int | Unset = UNSET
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

        typ = self.typ

        usability = self.usability

        due = self.due

        disc = self.disc

        pct_disc = self.pct_disc

        cr_limit_auth = self.cr_limit_auth

        inactive = self.inactive

        cur_exch = self.cur_exch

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
        if typ is not UNSET:
            field_dict["Typ"] = typ
        if usability is not UNSET:
            field_dict["Usability"] = usability
        if due is not UNSET:
            field_dict["Due"] = due
        if disc is not UNSET:
            field_dict["Disc"] = disc
        if pct_disc is not UNSET:
            field_dict["PctDisc"] = pct_disc
        if cr_limit_auth is not UNSET:
            field_dict["CrLimitAuth"] = cr_limit_auth
        if inactive is not UNSET:
            field_dict["Inactive"] = inactive
        if cur_exch is not UNSET:
            field_dict["CurExch"] = cur_exch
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

        typ = d.pop("Typ", UNSET)

        usability = d.pop("Usability", UNSET)

        due = d.pop("Due", UNSET)

        disc = d.pop("Disc", UNSET)

        pct_disc = d.pop("PctDisc", UNSET)

        cr_limit_auth = d.pop("CrLimitAuth", UNSET)

        inactive = d.pop("Inactive", UNSET)

        cur_exch = d.pop("CurExch", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        cotrm = cls(
            id=id,
            des=des,
            typ=typ,
            usability=usability,
            due=due,
            disc=disc,
            pct_disc=pct_disc,
            cr_limit_auth=cr_limit_auth,
            inactive=inactive,
            cur_exch=cur_exch,
            ts=ts,
        )

        return cotrm
