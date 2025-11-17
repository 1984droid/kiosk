from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTREB")


@_attrs_define
class PTREB:
    id: int | Unset = UNSET
    des: None | str | Unset = UNSET
    ref: None | str | Unset = UNSET
    type_: int | Unset = UNSET
    date_start: datetime.datetime | Unset = UNSET
    date_end: datetime.datetime | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    src_id: None | str | Unset = UNSET
    cla_id: None | str | Unset = UNSET
    ven_prt_id: None | str | Unset = UNSET
    ven_id: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    formula_pt: None | str | Unset = UNSET
    formula_sv: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        ref: None | str | Unset
        if isinstance(self.ref, Unset):
            ref = UNSET
        else:
            ref = self.ref

        type_ = self.type_

        date_start: str | Unset = UNSET
        if not isinstance(self.date_start, Unset):
            date_start = self.date_start.isoformat()

        date_end: str | Unset = UNSET
        if not isinstance(self.date_end, Unset):
            date_end = self.date_end.isoformat()

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        src_id: None | str | Unset
        if isinstance(self.src_id, Unset):
            src_id = UNSET
        else:
            src_id = self.src_id

        cla_id: None | str | Unset
        if isinstance(self.cla_id, Unset):
            cla_id = UNSET
        else:
            cla_id = self.cla_id

        ven_prt_id: None | str | Unset
        if isinstance(self.ven_prt_id, Unset):
            ven_prt_id = UNSET
        else:
            ven_prt_id = self.ven_prt_id

        ven_id: None | str | Unset
        if isinstance(self.ven_id, Unset):
            ven_id = UNSET
        else:
            ven_id = self.ven_id

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        formula_pt: None | str | Unset
        if isinstance(self.formula_pt, Unset):
            formula_pt = UNSET
        else:
            formula_pt = self.formula_pt

        formula_sv: None | str | Unset
        if isinstance(self.formula_sv, Unset):
            formula_sv = UNSET
        else:
            formula_sv = self.formula_sv

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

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
        if des is not UNSET:
            field_dict["Des"] = des
        if ref is not UNSET:
            field_dict["Ref"] = ref
        if type_ is not UNSET:
            field_dict["Type"] = type_
        if date_start is not UNSET:
            field_dict["DateStart"] = date_start
        if date_end is not UNSET:
            field_dict["DateEnd"] = date_end
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if src_id is not UNSET:
            field_dict["SrcId"] = src_id
        if cla_id is not UNSET:
            field_dict["ClaId"] = cla_id
        if ven_prt_id is not UNSET:
            field_dict["VenPrtId"] = ven_prt_id
        if ven_id is not UNSET:
            field_dict["VenId"] = ven_id
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if formula_pt is not UNSET:
            field_dict["FormulaPt"] = formula_pt
        if formula_sv is not UNSET:
            field_dict["FormulaSv"] = formula_sv
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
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

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ref = _parse_ref(d.pop("Ref", UNSET))

        type_ = d.pop("Type", UNSET)

        _date_start = d.pop("DateStart", UNSET)
        date_start: datetime.datetime | Unset
        if isinstance(_date_start, Unset):
            date_start = UNSET
        else:
            date_start = isoparse(_date_start)

        _date_end = d.pop("DateEnd", UNSET)
        date_end: datetime.datetime | Unset
        if isinstance(_date_end, Unset):
            date_end = UNSET
        else:
            date_end = isoparse(_date_end)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_src_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        src_id = _parse_src_id(d.pop("SrcId", UNSET))

        def _parse_cla_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cla_id = _parse_cla_id(d.pop("ClaId", UNSET))

        def _parse_ven_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_prt_id = _parse_ven_prt_id(d.pop("VenPrtId", UNSET))

        def _parse_ven_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_id = _parse_ven_id(d.pop("VenId", UNSET))

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        def _parse_formula_pt(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula_pt = _parse_formula_pt(d.pop("FormulaPt", UNSET))

        def _parse_formula_sv(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula_sv = _parse_formula_sv(d.pop("FormulaSv", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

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

        ptreb = cls(
            id=id,
            des=des,
            ref=ref,
            type_=type_,
            date_start=date_start,
            date_end=date_end,
            brn_id=brn_id,
            src_id=src_id,
            cla_id=cla_id,
            ven_prt_id=ven_prt_id,
            ven_id=ven_id,
            cus_id=cus_id,
            formula_pt=formula_pt,
            formula_sv=formula_sv,
            emp_id=emp_id,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return ptreb
