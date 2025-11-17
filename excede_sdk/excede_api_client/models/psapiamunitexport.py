from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSAPIAMUNITEXPORT")


@_attrs_define
class PSAPIAMUNITEXPORT:
    unt_id: None | str | Unset = UNSET
    fleet_unt_id: None | str | Unset = UNSET
    model_year: None | str | Unset = UNSET
    make: None | str | Unset = UNSET
    model: None | str | Unset = UNSET
    vin: None | str | Unset = UNSET
    typ_id: None | str | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    condition: int | None | Unset = UNSET
    excede_depr: None | str | Unset = UNSET
    mca_id: None | str | Unset = UNSET
    mca_id_cr: None | str | Unset = UNSET
    mca_id_db: None | str | Unset = UNSET
    am_typ: int | None | Unset = UNSET
    date_dep_start: datetime.datetime | None | Unset = UNSET
    date_dep_end: datetime.datetime | None | Unset = UNSET
    cap_cost: float | None | Unset = UNSET
    amt_our_cost: float | None | Unset = UNSET
    amt_note: float | None | Unset = UNSET
    amt_salvage: float | None | Unset = UNSET
    date_in_service: datetime.datetime | None | Unset = UNSET
    marketability: int | None | Unset = UNSET
    mo_depr: float | None | Unset = UNSET
    mult_exp_gl: None | str | Unset = UNSET
    ctrl: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    am_typ_2: int | None | Unset = UNSET
    date_start: datetime.datetime | None | Unset = UNSET
    date_end: datetime.datetime | None | Unset = UNSET
    date_pmt_fst: datetime.datetime | None | Unset = UNSET
    mca_id_2: None | str | Unset = UNSET
    mca_id_db_2: None | str | Unset = UNSET
    mca_id_cr_2: None | str | Unset = UNSET
    amt_note_2: float | None | Unset = UNSET
    pct_int: float | None | Unset = UNSET
    amt_int_fst: float | None | Unset = UNSET
    amt_pmt: float | None | Unset = UNSET
    amt_pmt_ppl: float | None | Unset = UNSET
    status: int | None | Unset = UNSET
    asset_typ: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        fleet_unt_id: None | str | Unset
        if isinstance(self.fleet_unt_id, Unset):
            fleet_unt_id = UNSET
        else:
            fleet_unt_id = self.fleet_unt_id

        model_year: None | str | Unset
        if isinstance(self.model_year, Unset):
            model_year = UNSET
        else:
            model_year = self.model_year

        make: None | str | Unset
        if isinstance(self.make, Unset):
            make = UNSET
        else:
            make = self.make

        model: None | str | Unset
        if isinstance(self.model, Unset):
            model = UNSET
        else:
            model = self.model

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

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        condition: int | None | Unset
        if isinstance(self.condition, Unset):
            condition = UNSET
        else:
            condition = self.condition

        excede_depr: None | str | Unset
        if isinstance(self.excede_depr, Unset):
            excede_depr = UNSET
        else:
            excede_depr = self.excede_depr

        mca_id: None | str | Unset
        if isinstance(self.mca_id, Unset):
            mca_id = UNSET
        else:
            mca_id = self.mca_id

        mca_id_cr: None | str | Unset
        if isinstance(self.mca_id_cr, Unset):
            mca_id_cr = UNSET
        else:
            mca_id_cr = self.mca_id_cr

        mca_id_db: None | str | Unset
        if isinstance(self.mca_id_db, Unset):
            mca_id_db = UNSET
        else:
            mca_id_db = self.mca_id_db

        am_typ: int | None | Unset
        if isinstance(self.am_typ, Unset):
            am_typ = UNSET
        else:
            am_typ = self.am_typ

        date_dep_start: None | str | Unset
        if isinstance(self.date_dep_start, Unset):
            date_dep_start = UNSET
        elif isinstance(self.date_dep_start, datetime.datetime):
            date_dep_start = self.date_dep_start.isoformat()
        else:
            date_dep_start = self.date_dep_start

        date_dep_end: None | str | Unset
        if isinstance(self.date_dep_end, Unset):
            date_dep_end = UNSET
        elif isinstance(self.date_dep_end, datetime.datetime):
            date_dep_end = self.date_dep_end.isoformat()
        else:
            date_dep_end = self.date_dep_end

        cap_cost: float | None | Unset
        if isinstance(self.cap_cost, Unset):
            cap_cost = UNSET
        else:
            cap_cost = self.cap_cost

        amt_our_cost: float | None | Unset
        if isinstance(self.amt_our_cost, Unset):
            amt_our_cost = UNSET
        else:
            amt_our_cost = self.amt_our_cost

        amt_note: float | None | Unset
        if isinstance(self.amt_note, Unset):
            amt_note = UNSET
        else:
            amt_note = self.amt_note

        amt_salvage: float | None | Unset
        if isinstance(self.amt_salvage, Unset):
            amt_salvage = UNSET
        else:
            amt_salvage = self.amt_salvage

        date_in_service: None | str | Unset
        if isinstance(self.date_in_service, Unset):
            date_in_service = UNSET
        elif isinstance(self.date_in_service, datetime.datetime):
            date_in_service = self.date_in_service.isoformat()
        else:
            date_in_service = self.date_in_service

        marketability: int | None | Unset
        if isinstance(self.marketability, Unset):
            marketability = UNSET
        else:
            marketability = self.marketability

        mo_depr: float | None | Unset
        if isinstance(self.mo_depr, Unset):
            mo_depr = UNSET
        else:
            mo_depr = self.mo_depr

        mult_exp_gl: None | str | Unset
        if isinstance(self.mult_exp_gl, Unset):
            mult_exp_gl = UNSET
        else:
            mult_exp_gl = self.mult_exp_gl

        ctrl: None | str | Unset
        if isinstance(self.ctrl, Unset):
            ctrl = UNSET
        else:
            ctrl = self.ctrl

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        am_typ_2: int | None | Unset
        if isinstance(self.am_typ_2, Unset):
            am_typ_2 = UNSET
        else:
            am_typ_2 = self.am_typ_2

        date_start: None | str | Unset
        if isinstance(self.date_start, Unset):
            date_start = UNSET
        elif isinstance(self.date_start, datetime.datetime):
            date_start = self.date_start.isoformat()
        else:
            date_start = self.date_start

        date_end: None | str | Unset
        if isinstance(self.date_end, Unset):
            date_end = UNSET
        elif isinstance(self.date_end, datetime.datetime):
            date_end = self.date_end.isoformat()
        else:
            date_end = self.date_end

        date_pmt_fst: None | str | Unset
        if isinstance(self.date_pmt_fst, Unset):
            date_pmt_fst = UNSET
        elif isinstance(self.date_pmt_fst, datetime.datetime):
            date_pmt_fst = self.date_pmt_fst.isoformat()
        else:
            date_pmt_fst = self.date_pmt_fst

        mca_id_2: None | str | Unset
        if isinstance(self.mca_id_2, Unset):
            mca_id_2 = UNSET
        else:
            mca_id_2 = self.mca_id_2

        mca_id_db_2: None | str | Unset
        if isinstance(self.mca_id_db_2, Unset):
            mca_id_db_2 = UNSET
        else:
            mca_id_db_2 = self.mca_id_db_2

        mca_id_cr_2: None | str | Unset
        if isinstance(self.mca_id_cr_2, Unset):
            mca_id_cr_2 = UNSET
        else:
            mca_id_cr_2 = self.mca_id_cr_2

        amt_note_2: float | None | Unset
        if isinstance(self.amt_note_2, Unset):
            amt_note_2 = UNSET
        else:
            amt_note_2 = self.amt_note_2

        pct_int: float | None | Unset
        if isinstance(self.pct_int, Unset):
            pct_int = UNSET
        else:
            pct_int = self.pct_int

        amt_int_fst: float | None | Unset
        if isinstance(self.amt_int_fst, Unset):
            amt_int_fst = UNSET
        else:
            amt_int_fst = self.amt_int_fst

        amt_pmt: float | None | Unset
        if isinstance(self.amt_pmt, Unset):
            amt_pmt = UNSET
        else:
            amt_pmt = self.amt_pmt

        amt_pmt_ppl: float | None | Unset
        if isinstance(self.amt_pmt_ppl, Unset):
            amt_pmt_ppl = UNSET
        else:
            amt_pmt_ppl = self.amt_pmt_ppl

        status: int | None | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        asset_typ: int | None | Unset
        if isinstance(self.asset_typ, Unset):
            asset_typ = UNSET
        else:
            asset_typ = self.asset_typ

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if fleet_unt_id is not UNSET:
            field_dict["FleetUntId"] = fleet_unt_id
        if model_year is not UNSET:
            field_dict["ModelYear"] = model_year
        if make is not UNSET:
            field_dict["Make"] = make
        if model is not UNSET:
            field_dict["Model"] = model
        if vin is not UNSET:
            field_dict["Vin"] = vin
        if typ_id is not UNSET:
            field_dict["TypId"] = typ_id
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if condition is not UNSET:
            field_dict["Condition"] = condition
        if excede_depr is not UNSET:
            field_dict["ExcedeDepr"] = excede_depr
        if mca_id is not UNSET:
            field_dict["McaId"] = mca_id
        if mca_id_cr is not UNSET:
            field_dict["McaIdCr"] = mca_id_cr
        if mca_id_db is not UNSET:
            field_dict["McaIdDb"] = mca_id_db
        if am_typ is not UNSET:
            field_dict["AmTyp"] = am_typ
        if date_dep_start is not UNSET:
            field_dict["DateDepStart"] = date_dep_start
        if date_dep_end is not UNSET:
            field_dict["DateDepEnd"] = date_dep_end
        if cap_cost is not UNSET:
            field_dict["CapCost"] = cap_cost
        if amt_our_cost is not UNSET:
            field_dict["AmtOurCost"] = amt_our_cost
        if amt_note is not UNSET:
            field_dict["AmtNote"] = amt_note
        if amt_salvage is not UNSET:
            field_dict["AmtSalvage"] = amt_salvage
        if date_in_service is not UNSET:
            field_dict["DateInService"] = date_in_service
        if marketability is not UNSET:
            field_dict["Marketability"] = marketability
        if mo_depr is not UNSET:
            field_dict["MoDepr"] = mo_depr
        if mult_exp_gl is not UNSET:
            field_dict["MultExpGl"] = mult_exp_gl
        if ctrl is not UNSET:
            field_dict["Ctrl"] = ctrl
        if des is not UNSET:
            field_dict["Des"] = des
        if am_typ_2 is not UNSET:
            field_dict["AmTyp2"] = am_typ_2
        if date_start is not UNSET:
            field_dict["DateStart"] = date_start
        if date_end is not UNSET:
            field_dict["DateEnd"] = date_end
        if date_pmt_fst is not UNSET:
            field_dict["DatePmtFst"] = date_pmt_fst
        if mca_id_2 is not UNSET:
            field_dict["McaId2"] = mca_id_2
        if mca_id_db_2 is not UNSET:
            field_dict["McaIdDb2"] = mca_id_db_2
        if mca_id_cr_2 is not UNSET:
            field_dict["McaIdCr2"] = mca_id_cr_2
        if amt_note_2 is not UNSET:
            field_dict["AmtNote2"] = amt_note_2
        if pct_int is not UNSET:
            field_dict["PctInt"] = pct_int
        if amt_int_fst is not UNSET:
            field_dict["AmtIntFst"] = amt_int_fst
        if amt_pmt is not UNSET:
            field_dict["AmtPmt"] = amt_pmt
        if amt_pmt_ppl is not UNSET:
            field_dict["AmtPmtPpl"] = amt_pmt_ppl
        if status is not UNSET:
            field_dict["Status"] = status
        if asset_typ is not UNSET:
            field_dict["AssetTyp"] = asset_typ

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

        def _parse_fleet_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fleet_unt_id = _parse_fleet_unt_id(d.pop("FleetUntId", UNSET))

        def _parse_model_year(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model_year = _parse_model_year(d.pop("ModelYear", UNSET))

        def _parse_make(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        make = _parse_make(d.pop("Make", UNSET))

        def _parse_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model = _parse_model(d.pop("Model", UNSET))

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

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_condition(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        condition = _parse_condition(d.pop("Condition", UNSET))

        def _parse_excede_depr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        excede_depr = _parse_excede_depr(d.pop("ExcedeDepr", UNSET))

        def _parse_mca_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id = _parse_mca_id(d.pop("McaId", UNSET))

        def _parse_mca_id_cr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_cr = _parse_mca_id_cr(d.pop("McaIdCr", UNSET))

        def _parse_mca_id_db(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_db = _parse_mca_id_db(d.pop("McaIdDb", UNSET))

        def _parse_am_typ(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        am_typ = _parse_am_typ(d.pop("AmTyp", UNSET))

        def _parse_date_dep_start(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_dep_start_type_0 = isoparse(data)

                return date_dep_start_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_dep_start = _parse_date_dep_start(d.pop("DateDepStart", UNSET))

        def _parse_date_dep_end(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_dep_end_type_0 = isoparse(data)

                return date_dep_end_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_dep_end = _parse_date_dep_end(d.pop("DateDepEnd", UNSET))

        def _parse_cap_cost(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cap_cost = _parse_cap_cost(d.pop("CapCost", UNSET))

        def _parse_amt_our_cost(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_our_cost = _parse_amt_our_cost(d.pop("AmtOurCost", UNSET))

        def _parse_amt_note(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_note = _parse_amt_note(d.pop("AmtNote", UNSET))

        def _parse_amt_salvage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_salvage = _parse_amt_salvage(d.pop("AmtSalvage", UNSET))

        def _parse_date_in_service(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_in_service_type_0 = isoparse(data)

                return date_in_service_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_in_service = _parse_date_in_service(d.pop("DateInService", UNSET))

        def _parse_marketability(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        marketability = _parse_marketability(d.pop("Marketability", UNSET))

        def _parse_mo_depr(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        mo_depr = _parse_mo_depr(d.pop("MoDepr", UNSET))

        def _parse_mult_exp_gl(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mult_exp_gl = _parse_mult_exp_gl(d.pop("MultExpGl", UNSET))

        def _parse_ctrl(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ctrl = _parse_ctrl(d.pop("Ctrl", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_am_typ_2(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        am_typ_2 = _parse_am_typ_2(d.pop("AmTyp2", UNSET))

        def _parse_date_start(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_start_type_0 = isoparse(data)

                return date_start_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_start = _parse_date_start(d.pop("DateStart", UNSET))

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

        def _parse_date_pmt_fst(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_pmt_fst_type_0 = isoparse(data)

                return date_pmt_fst_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_pmt_fst = _parse_date_pmt_fst(d.pop("DatePmtFst", UNSET))

        def _parse_mca_id_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_2 = _parse_mca_id_2(d.pop("McaId2", UNSET))

        def _parse_mca_id_db_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_db_2 = _parse_mca_id_db_2(d.pop("McaIdDb2", UNSET))

        def _parse_mca_id_cr_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_cr_2 = _parse_mca_id_cr_2(d.pop("McaIdCr2", UNSET))

        def _parse_amt_note_2(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_note_2 = _parse_amt_note_2(d.pop("AmtNote2", UNSET))

        def _parse_pct_int(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        pct_int = _parse_pct_int(d.pop("PctInt", UNSET))

        def _parse_amt_int_fst(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_int_fst = _parse_amt_int_fst(d.pop("AmtIntFst", UNSET))

        def _parse_amt_pmt(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_pmt = _parse_amt_pmt(d.pop("AmtPmt", UNSET))

        def _parse_amt_pmt_ppl(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_pmt_ppl = _parse_amt_pmt_ppl(d.pop("AmtPmtPpl", UNSET))

        def _parse_status(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        status = _parse_status(d.pop("Status", UNSET))

        def _parse_asset_typ(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        asset_typ = _parse_asset_typ(d.pop("AssetTyp", UNSET))

        psapiamunitexport = cls(
            unt_id=unt_id,
            fleet_unt_id=fleet_unt_id,
            model_year=model_year,
            make=make,
            model=model,
            vin=vin,
            typ_id=typ_id,
            brn_id=brn_id,
            condition=condition,
            excede_depr=excede_depr,
            mca_id=mca_id,
            mca_id_cr=mca_id_cr,
            mca_id_db=mca_id_db,
            am_typ=am_typ,
            date_dep_start=date_dep_start,
            date_dep_end=date_dep_end,
            cap_cost=cap_cost,
            amt_our_cost=amt_our_cost,
            amt_note=amt_note,
            amt_salvage=amt_salvage,
            date_in_service=date_in_service,
            marketability=marketability,
            mo_depr=mo_depr,
            mult_exp_gl=mult_exp_gl,
            ctrl=ctrl,
            des=des,
            am_typ_2=am_typ_2,
            date_start=date_start,
            date_end=date_end,
            date_pmt_fst=date_pmt_fst,
            mca_id_2=mca_id_2,
            mca_id_db_2=mca_id_db_2,
            mca_id_cr_2=mca_id_cr_2,
            amt_note_2=amt_note_2,
            pct_int=pct_int,
            amt_int_fst=amt_int_fst,
            amt_pmt=amt_pmt,
            amt_pmt_ppl=amt_pmt_ppl,
            status=status,
            asset_typ=asset_typ,
        )

        return psapiamunitexport
