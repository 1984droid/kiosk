from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSAPIAMCOASTDASH")


@_attrs_define
class PSAPIAMCOASTDASH:
    ast_id: None | str | Unset = UNSET
    serial_nbr: None | str | Unset = UNSET
    part_nbr: None | str | Unset = UNSET
    mfgr: None | str | Unset = UNSET
    model: None | str | Unset = UNSET
    model_nbr: None | str | Unset = UNSET
    model_year: None | str | Unset = UNSET
    ast_tag: None | str | Unset = UNSET
    mca_id_inventory: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    cus_name: None | str | Unset = UNSET
    date_in_service: datetime.datetime | Unset = UNSET
    date_receive: datetime.datetime | Unset = UNSET
    date_retire: datetime.datetime | Unset = UNSET
    date_sched_expire: datetime.datetime | Unset = UNSET
    type_: None | str | Unset = UNSET
    status: int | Unset = UNSET
    amt_cap_cost: float | Unset = UNSET
    amt_book_value: float | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    loc_id: None | str | Unset = UNSET
    pur_emp_id: None | str | Unset = UNSET
    pur_ven_id: None | str | Unset = UNSET
    alt_ast_id: None | str | Unset = UNSET
    component_serial_nbr: None | str | Unset = UNSET
    date_dep_start: datetime.datetime | None | Unset = UNSET
    date_dep_end: datetime.datetime | None | Unset = UNSET
    amt_salvage: float | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    not_id: int | Unset = UNSET
    ast_misc_1: None | str | Unset = UNSET
    ast_misc_2: None | str | Unset = UNSET
    ast_misc_3: None | str | Unset = UNSET
    ast_misc_4: None | str | Unset = UNSET
    ast_misc_5: None | str | Unset = UNSET
    ast_misc_6: None | str | Unset = UNSET
    ast_misc_7: None | str | Unset = UNSET
    ast_misc_8: None | str | Unset = UNSET
    ast_misc_9: None | str | Unset = UNSET
    ast_misc_10: None | str | Unset = UNSET
    ast_misc_11: None | str | Unset = UNSET
    ast_misc_12: None | str | Unset = UNSET
    ast_misc_13: None | str | Unset = UNSET
    ast_misc_14: None | str | Unset = UNSET
    ast_misc_15: None | str | Unset = UNSET
    ast_misc_16: None | str | Unset = UNSET
    ast_misc_17: None | str | Unset = UNSET
    ast_misc_18: None | str | Unset = UNSET
    ast_misc_19: None | str | Unset = UNSET
    ast_misc_20: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET
    has_depreciations: int | None | Unset = UNSET
    has_note_payments: int | None | Unset = UNSET
    loc_id_changed: int | None | Unset = UNSET
    typ_id_changed: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        ast_id: None | str | Unset
        if isinstance(self.ast_id, Unset):
            ast_id = UNSET
        else:
            ast_id = self.ast_id

        serial_nbr: None | str | Unset
        if isinstance(self.serial_nbr, Unset):
            serial_nbr = UNSET
        else:
            serial_nbr = self.serial_nbr

        part_nbr: None | str | Unset
        if isinstance(self.part_nbr, Unset):
            part_nbr = UNSET
        else:
            part_nbr = self.part_nbr

        mfgr: None | str | Unset
        if isinstance(self.mfgr, Unset):
            mfgr = UNSET
        else:
            mfgr = self.mfgr

        model: None | str | Unset
        if isinstance(self.model, Unset):
            model = UNSET
        else:
            model = self.model

        model_nbr: None | str | Unset
        if isinstance(self.model_nbr, Unset):
            model_nbr = UNSET
        else:
            model_nbr = self.model_nbr

        model_year: None | str | Unset
        if isinstance(self.model_year, Unset):
            model_year = UNSET
        else:
            model_year = self.model_year

        ast_tag: None | str | Unset
        if isinstance(self.ast_tag, Unset):
            ast_tag = UNSET
        else:
            ast_tag = self.ast_tag

        mca_id_inventory: None | str | Unset
        if isinstance(self.mca_id_inventory, Unset):
            mca_id_inventory = UNSET
        else:
            mca_id_inventory = self.mca_id_inventory

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        cus_name: None | str | Unset
        if isinstance(self.cus_name, Unset):
            cus_name = UNSET
        else:
            cus_name = self.cus_name

        date_in_service: str | Unset = UNSET
        if not isinstance(self.date_in_service, Unset):
            date_in_service = self.date_in_service.isoformat()

        date_receive: str | Unset = UNSET
        if not isinstance(self.date_receive, Unset):
            date_receive = self.date_receive.isoformat()

        date_retire: str | Unset = UNSET
        if not isinstance(self.date_retire, Unset):
            date_retire = self.date_retire.isoformat()

        date_sched_expire: str | Unset = UNSET
        if not isinstance(self.date_sched_expire, Unset):
            date_sched_expire = self.date_sched_expire.isoformat()

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        status = self.status

        amt_cap_cost = self.amt_cap_cost

        amt_book_value = self.amt_book_value

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        loc_id: None | str | Unset
        if isinstance(self.loc_id, Unset):
            loc_id = UNSET
        else:
            loc_id = self.loc_id

        pur_emp_id: None | str | Unset
        if isinstance(self.pur_emp_id, Unset):
            pur_emp_id = UNSET
        else:
            pur_emp_id = self.pur_emp_id

        pur_ven_id: None | str | Unset
        if isinstance(self.pur_ven_id, Unset):
            pur_ven_id = UNSET
        else:
            pur_ven_id = self.pur_ven_id

        alt_ast_id: None | str | Unset
        if isinstance(self.alt_ast_id, Unset):
            alt_ast_id = UNSET
        else:
            alt_ast_id = self.alt_ast_id

        component_serial_nbr: None | str | Unset
        if isinstance(self.component_serial_nbr, Unset):
            component_serial_nbr = UNSET
        else:
            component_serial_nbr = self.component_serial_nbr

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

        amt_salvage = self.amt_salvage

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

        not_id = self.not_id

        ast_misc_1: None | str | Unset
        if isinstance(self.ast_misc_1, Unset):
            ast_misc_1 = UNSET
        else:
            ast_misc_1 = self.ast_misc_1

        ast_misc_2: None | str | Unset
        if isinstance(self.ast_misc_2, Unset):
            ast_misc_2 = UNSET
        else:
            ast_misc_2 = self.ast_misc_2

        ast_misc_3: None | str | Unset
        if isinstance(self.ast_misc_3, Unset):
            ast_misc_3 = UNSET
        else:
            ast_misc_3 = self.ast_misc_3

        ast_misc_4: None | str | Unset
        if isinstance(self.ast_misc_4, Unset):
            ast_misc_4 = UNSET
        else:
            ast_misc_4 = self.ast_misc_4

        ast_misc_5: None | str | Unset
        if isinstance(self.ast_misc_5, Unset):
            ast_misc_5 = UNSET
        else:
            ast_misc_5 = self.ast_misc_5

        ast_misc_6: None | str | Unset
        if isinstance(self.ast_misc_6, Unset):
            ast_misc_6 = UNSET
        else:
            ast_misc_6 = self.ast_misc_6

        ast_misc_7: None | str | Unset
        if isinstance(self.ast_misc_7, Unset):
            ast_misc_7 = UNSET
        else:
            ast_misc_7 = self.ast_misc_7

        ast_misc_8: None | str | Unset
        if isinstance(self.ast_misc_8, Unset):
            ast_misc_8 = UNSET
        else:
            ast_misc_8 = self.ast_misc_8

        ast_misc_9: None | str | Unset
        if isinstance(self.ast_misc_9, Unset):
            ast_misc_9 = UNSET
        else:
            ast_misc_9 = self.ast_misc_9

        ast_misc_10: None | str | Unset
        if isinstance(self.ast_misc_10, Unset):
            ast_misc_10 = UNSET
        else:
            ast_misc_10 = self.ast_misc_10

        ast_misc_11: None | str | Unset
        if isinstance(self.ast_misc_11, Unset):
            ast_misc_11 = UNSET
        else:
            ast_misc_11 = self.ast_misc_11

        ast_misc_12: None | str | Unset
        if isinstance(self.ast_misc_12, Unset):
            ast_misc_12 = UNSET
        else:
            ast_misc_12 = self.ast_misc_12

        ast_misc_13: None | str | Unset
        if isinstance(self.ast_misc_13, Unset):
            ast_misc_13 = UNSET
        else:
            ast_misc_13 = self.ast_misc_13

        ast_misc_14: None | str | Unset
        if isinstance(self.ast_misc_14, Unset):
            ast_misc_14 = UNSET
        else:
            ast_misc_14 = self.ast_misc_14

        ast_misc_15: None | str | Unset
        if isinstance(self.ast_misc_15, Unset):
            ast_misc_15 = UNSET
        else:
            ast_misc_15 = self.ast_misc_15

        ast_misc_16: None | str | Unset
        if isinstance(self.ast_misc_16, Unset):
            ast_misc_16 = UNSET
        else:
            ast_misc_16 = self.ast_misc_16

        ast_misc_17: None | str | Unset
        if isinstance(self.ast_misc_17, Unset):
            ast_misc_17 = UNSET
        else:
            ast_misc_17 = self.ast_misc_17

        ast_misc_18: None | str | Unset
        if isinstance(self.ast_misc_18, Unset):
            ast_misc_18 = UNSET
        else:
            ast_misc_18 = self.ast_misc_18

        ast_misc_19: None | str | Unset
        if isinstance(self.ast_misc_19, Unset):
            ast_misc_19 = UNSET
        else:
            ast_misc_19 = self.ast_misc_19

        ast_misc_20: None | str | Unset
        if isinstance(self.ast_misc_20, Unset):
            ast_misc_20 = UNSET
        else:
            ast_misc_20 = self.ast_misc_20

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        has_depreciations: int | None | Unset
        if isinstance(self.has_depreciations, Unset):
            has_depreciations = UNSET
        else:
            has_depreciations = self.has_depreciations

        has_note_payments: int | None | Unset
        if isinstance(self.has_note_payments, Unset):
            has_note_payments = UNSET
        else:
            has_note_payments = self.has_note_payments

        loc_id_changed: int | None | Unset
        if isinstance(self.loc_id_changed, Unset):
            loc_id_changed = UNSET
        else:
            loc_id_changed = self.loc_id_changed

        typ_id_changed: int | None | Unset
        if isinstance(self.typ_id_changed, Unset):
            typ_id_changed = UNSET
        else:
            typ_id_changed = self.typ_id_changed

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if ast_id is not UNSET:
            field_dict["AstId"] = ast_id
        if serial_nbr is not UNSET:
            field_dict["SerialNbr"] = serial_nbr
        if part_nbr is not UNSET:
            field_dict["PartNbr"] = part_nbr
        if mfgr is not UNSET:
            field_dict["Mfgr"] = mfgr
        if model is not UNSET:
            field_dict["Model"] = model
        if model_nbr is not UNSET:
            field_dict["ModelNbr"] = model_nbr
        if model_year is not UNSET:
            field_dict["ModelYear"] = model_year
        if ast_tag is not UNSET:
            field_dict["AstTag"] = ast_tag
        if mca_id_inventory is not UNSET:
            field_dict["McaIdInventory"] = mca_id_inventory
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if cus_name is not UNSET:
            field_dict["CusName"] = cus_name
        if date_in_service is not UNSET:
            field_dict["DateInService"] = date_in_service
        if date_receive is not UNSET:
            field_dict["DateReceive"] = date_receive
        if date_retire is not UNSET:
            field_dict["DateRetire"] = date_retire
        if date_sched_expire is not UNSET:
            field_dict["DateSchedExpire"] = date_sched_expire
        if type_ is not UNSET:
            field_dict["Type"] = type_
        if status is not UNSET:
            field_dict["Status"] = status
        if amt_cap_cost is not UNSET:
            field_dict["AmtCapCost"] = amt_cap_cost
        if amt_book_value is not UNSET:
            field_dict["AmtBookValue"] = amt_book_value
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if loc_id is not UNSET:
            field_dict["LocId"] = loc_id
        if pur_emp_id is not UNSET:
            field_dict["PurEmpId"] = pur_emp_id
        if pur_ven_id is not UNSET:
            field_dict["PurVenId"] = pur_ven_id
        if alt_ast_id is not UNSET:
            field_dict["AltAstId"] = alt_ast_id
        if component_serial_nbr is not UNSET:
            field_dict["ComponentSerialNbr"] = component_serial_nbr
        if date_dep_start is not UNSET:
            field_dict["DateDepStart"] = date_dep_start
        if date_dep_end is not UNSET:
            field_dict["DateDepEnd"] = date_dep_end
        if amt_salvage is not UNSET:
            field_dict["AmtSalvage"] = amt_salvage
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if not_id is not UNSET:
            field_dict["NotId"] = not_id
        if ast_misc_1 is not UNSET:
            field_dict["AstMisc1"] = ast_misc_1
        if ast_misc_2 is not UNSET:
            field_dict["AstMisc2"] = ast_misc_2
        if ast_misc_3 is not UNSET:
            field_dict["AstMisc3"] = ast_misc_3
        if ast_misc_4 is not UNSET:
            field_dict["AstMisc4"] = ast_misc_4
        if ast_misc_5 is not UNSET:
            field_dict["AstMisc5"] = ast_misc_5
        if ast_misc_6 is not UNSET:
            field_dict["AstMisc6"] = ast_misc_6
        if ast_misc_7 is not UNSET:
            field_dict["AstMisc7"] = ast_misc_7
        if ast_misc_8 is not UNSET:
            field_dict["AstMisc8"] = ast_misc_8
        if ast_misc_9 is not UNSET:
            field_dict["AstMisc9"] = ast_misc_9
        if ast_misc_10 is not UNSET:
            field_dict["AstMisc10"] = ast_misc_10
        if ast_misc_11 is not UNSET:
            field_dict["AstMisc11"] = ast_misc_11
        if ast_misc_12 is not UNSET:
            field_dict["AstMisc12"] = ast_misc_12
        if ast_misc_13 is not UNSET:
            field_dict["AstMisc13"] = ast_misc_13
        if ast_misc_14 is not UNSET:
            field_dict["AstMisc14"] = ast_misc_14
        if ast_misc_15 is not UNSET:
            field_dict["AstMisc15"] = ast_misc_15
        if ast_misc_16 is not UNSET:
            field_dict["AstMisc16"] = ast_misc_16
        if ast_misc_17 is not UNSET:
            field_dict["AstMisc17"] = ast_misc_17
        if ast_misc_18 is not UNSET:
            field_dict["AstMisc18"] = ast_misc_18
        if ast_misc_19 is not UNSET:
            field_dict["AstMisc19"] = ast_misc_19
        if ast_misc_20 is not UNSET:
            field_dict["AstMisc20"] = ast_misc_20
        if ts is not UNSET:
            field_dict["TS"] = ts
        if has_depreciations is not UNSET:
            field_dict["HasDepreciations"] = has_depreciations
        if has_note_payments is not UNSET:
            field_dict["HasNotePayments"] = has_note_payments
        if loc_id_changed is not UNSET:
            field_dict["LocIdChanged"] = loc_id_changed
        if typ_id_changed is not UNSET:
            field_dict["TypIdChanged"] = typ_id_changed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_ast_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_id = _parse_ast_id(d.pop("AstId", UNSET))

        def _parse_serial_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        serial_nbr = _parse_serial_nbr(d.pop("SerialNbr", UNSET))

        def _parse_part_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        part_nbr = _parse_part_nbr(d.pop("PartNbr", UNSET))

        def _parse_mfgr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mfgr = _parse_mfgr(d.pop("Mfgr", UNSET))

        def _parse_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model = _parse_model(d.pop("Model", UNSET))

        def _parse_model_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model_nbr = _parse_model_nbr(d.pop("ModelNbr", UNSET))

        def _parse_model_year(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model_year = _parse_model_year(d.pop("ModelYear", UNSET))

        def _parse_ast_tag(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_tag = _parse_ast_tag(d.pop("AstTag", UNSET))

        def _parse_mca_id_inventory(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_inventory = _parse_mca_id_inventory(d.pop("McaIdInventory", UNSET))

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        def _parse_cus_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_name = _parse_cus_name(d.pop("CusName", UNSET))

        _date_in_service = d.pop("DateInService", UNSET)
        date_in_service: datetime.datetime | Unset
        if isinstance(_date_in_service, Unset):
            date_in_service = UNSET
        else:
            date_in_service = isoparse(_date_in_service)

        _date_receive = d.pop("DateReceive", UNSET)
        date_receive: datetime.datetime | Unset
        if isinstance(_date_receive, Unset):
            date_receive = UNSET
        else:
            date_receive = isoparse(_date_receive)

        _date_retire = d.pop("DateRetire", UNSET)
        date_retire: datetime.datetime | Unset
        if isinstance(_date_retire, Unset):
            date_retire = UNSET
        else:
            date_retire = isoparse(_date_retire)

        _date_sched_expire = d.pop("DateSchedExpire", UNSET)
        date_sched_expire: datetime.datetime | Unset
        if isinstance(_date_sched_expire, Unset):
            date_sched_expire = UNSET
        else:
            date_sched_expire = isoparse(_date_sched_expire)

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("Type", UNSET))

        status = d.pop("Status", UNSET)

        amt_cap_cost = d.pop("AmtCapCost", UNSET)

        amt_book_value = d.pop("AmtBookValue", UNSET)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_loc_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        loc_id = _parse_loc_id(d.pop("LocId", UNSET))

        def _parse_pur_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pur_emp_id = _parse_pur_emp_id(d.pop("PurEmpId", UNSET))

        def _parse_pur_ven_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pur_ven_id = _parse_pur_ven_id(d.pop("PurVenId", UNSET))

        def _parse_alt_ast_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt_ast_id = _parse_alt_ast_id(d.pop("AltAstId", UNSET))

        def _parse_component_serial_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        component_serial_nbr = _parse_component_serial_nbr(d.pop("ComponentSerialNbr", UNSET))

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

        amt_salvage = d.pop("AmtSalvage", UNSET)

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

        not_id = d.pop("NotId", UNSET)

        def _parse_ast_misc_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_1 = _parse_ast_misc_1(d.pop("AstMisc1", UNSET))

        def _parse_ast_misc_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_2 = _parse_ast_misc_2(d.pop("AstMisc2", UNSET))

        def _parse_ast_misc_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_3 = _parse_ast_misc_3(d.pop("AstMisc3", UNSET))

        def _parse_ast_misc_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_4 = _parse_ast_misc_4(d.pop("AstMisc4", UNSET))

        def _parse_ast_misc_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_5 = _parse_ast_misc_5(d.pop("AstMisc5", UNSET))

        def _parse_ast_misc_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_6 = _parse_ast_misc_6(d.pop("AstMisc6", UNSET))

        def _parse_ast_misc_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_7 = _parse_ast_misc_7(d.pop("AstMisc7", UNSET))

        def _parse_ast_misc_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_8 = _parse_ast_misc_8(d.pop("AstMisc8", UNSET))

        def _parse_ast_misc_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_9 = _parse_ast_misc_9(d.pop("AstMisc9", UNSET))

        def _parse_ast_misc_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_10 = _parse_ast_misc_10(d.pop("AstMisc10", UNSET))

        def _parse_ast_misc_11(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_11 = _parse_ast_misc_11(d.pop("AstMisc11", UNSET))

        def _parse_ast_misc_12(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_12 = _parse_ast_misc_12(d.pop("AstMisc12", UNSET))

        def _parse_ast_misc_13(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_13 = _parse_ast_misc_13(d.pop("AstMisc13", UNSET))

        def _parse_ast_misc_14(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_14 = _parse_ast_misc_14(d.pop("AstMisc14", UNSET))

        def _parse_ast_misc_15(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_15 = _parse_ast_misc_15(d.pop("AstMisc15", UNSET))

        def _parse_ast_misc_16(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_16 = _parse_ast_misc_16(d.pop("AstMisc16", UNSET))

        def _parse_ast_misc_17(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_17 = _parse_ast_misc_17(d.pop("AstMisc17", UNSET))

        def _parse_ast_misc_18(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_18 = _parse_ast_misc_18(d.pop("AstMisc18", UNSET))

        def _parse_ast_misc_19(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_19 = _parse_ast_misc_19(d.pop("AstMisc19", UNSET))

        def _parse_ast_misc_20(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_20 = _parse_ast_misc_20(d.pop("AstMisc20", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        def _parse_has_depreciations(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        has_depreciations = _parse_has_depreciations(d.pop("HasDepreciations", UNSET))

        def _parse_has_note_payments(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        has_note_payments = _parse_has_note_payments(d.pop("HasNotePayments", UNSET))

        def _parse_loc_id_changed(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        loc_id_changed = _parse_loc_id_changed(d.pop("LocIdChanged", UNSET))

        def _parse_typ_id_changed(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        typ_id_changed = _parse_typ_id_changed(d.pop("TypIdChanged", UNSET))

        psapiamcoastdash = cls(
            ast_id=ast_id,
            serial_nbr=serial_nbr,
            part_nbr=part_nbr,
            mfgr=mfgr,
            model=model,
            model_nbr=model_nbr,
            model_year=model_year,
            ast_tag=ast_tag,
            mca_id_inventory=mca_id_inventory,
            cus_id=cus_id,
            cus_name=cus_name,
            date_in_service=date_in_service,
            date_receive=date_receive,
            date_retire=date_retire,
            date_sched_expire=date_sched_expire,
            type_=type_,
            status=status,
            amt_cap_cost=amt_cap_cost,
            amt_book_value=amt_book_value,
            brn_id=brn_id,
            loc_id=loc_id,
            pur_emp_id=pur_emp_id,
            pur_ven_id=pur_ven_id,
            alt_ast_id=alt_ast_id,
            component_serial_nbr=component_serial_nbr,
            date_dep_start=date_dep_start,
            date_dep_end=date_dep_end,
            amt_salvage=amt_salvage,
            emp_id=emp_id,
            date_create=date_create,
            date_update=date_update,
            not_id=not_id,
            ast_misc_1=ast_misc_1,
            ast_misc_2=ast_misc_2,
            ast_misc_3=ast_misc_3,
            ast_misc_4=ast_misc_4,
            ast_misc_5=ast_misc_5,
            ast_misc_6=ast_misc_6,
            ast_misc_7=ast_misc_7,
            ast_misc_8=ast_misc_8,
            ast_misc_9=ast_misc_9,
            ast_misc_10=ast_misc_10,
            ast_misc_11=ast_misc_11,
            ast_misc_12=ast_misc_12,
            ast_misc_13=ast_misc_13,
            ast_misc_14=ast_misc_14,
            ast_misc_15=ast_misc_15,
            ast_misc_16=ast_misc_16,
            ast_misc_17=ast_misc_17,
            ast_misc_18=ast_misc_18,
            ast_misc_19=ast_misc_19,
            ast_misc_20=ast_misc_20,
            ts=ts,
            has_depreciations=has_depreciations,
            has_note_payments=has_note_payments,
            loc_id_changed=loc_id_changed,
            typ_id_changed=typ_id_changed,
        )

        return psapiamcoastdash
