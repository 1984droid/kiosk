from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSAPIAMVHVINDASH")


@_attrs_define
class PSAPIAMVHVINDASH:
    unt_id: None | str | Unset = UNSET
    vin: None | str | Unset = UNSET
    make: None | str | Unset = UNSET
    model: None | str | Unset = UNSET
    model_nbr: None | str | Unset = UNSET
    model_year: None | str | Unset = UNSET
    series: None | str | Unset = UNSET
    body_style: None | str | Unset = UNSET
    transmission: None | str | Unset = UNSET
    cylinders: int | Unset = UNSET
    hrs_engine: int | Unset = UNSET
    ext_color_code: None | str | Unset = UNSET
    ext_color: None | str | Unset = UNSET
    int_color_code: None | str | Unset = UNSET
    int_color: None | str | Unset = UNSET
    key_code_1: None | str | Unset = UNSET
    key_code_2: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    cus_name: None | str | Unset = UNSET
    odom: int | Unset = UNSET
    odom_typ: int | Unset = UNSET
    date_in_service: datetime.datetime | Unset = UNSET
    condition: int | Unset = UNSET
    typ_id: None | str | Unset = UNSET
    status: int | Unset = UNSET
    status_notes: None | str | Unset = UNSET
    marketability: int | Unset = UNSET
    amt_mfr_price: float | Unset = UNSET
    amt_mfr_cost: float | Unset = UNSET
    amt_adj_price: float | Unset = UNSET
    amt_adj_cost: float | Unset = UNSET
    amt_our_price: float | Unset = UNSET
    amt_our_cost: float | Unset = UNSET
    amt_hold_back: float | Unset = UNSET
    amt_rebate: float | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    loc_id: None | str | Unset = UNSET
    date_receive: datetime.datetime | Unset = UNSET
    pur_emp_id: None | str | Unset = UNSET
    pur_ven_id: None | str | Unset = UNSET
    date_count: datetime.datetime | Unset = UNSET
    count_emp_id: None | str | Unset = UNSET
    amt_dmv_fees: float | Unset = UNSET
    amt_dmv_fees_next: float | Unset = UNSET
    date_dmv_fees_expire: datetime.datetime | Unset = UNSET
    dmv_state: None | str | Unset = UNSET
    dmv_license: None | str | Unset = UNSET
    date_dmv_license_expire: datetime.datetime | Unset = UNSET
    dmv_notes: None | str | Unset = UNSET
    gvwr: int | Unset = UNSET
    fleet_unt_id: None | str | Unset = UNSET
    engine_mfr: None | str | Unset = UNSET
    engine_model: None | str | Unset = UNSET
    engine_serial_nbr: None | str | Unset = UNSET
    trans_mfr: None | str | Unset = UNSET
    trans_model: None | str | Unset = UNSET
    trans_serial_nbr: None | str | Unset = UNSET
    front_axle_mfr: None | str | Unset = UNSET
    front_axle_model: None | str | Unset = UNSET
    front_axle_serial_nbr: None | str | Unset = UNSET
    rear_front_axle_mfr: None | str | Unset = UNSET
    rear_front_axle_model: None | str | Unset = UNSET
    rear_front_axle_serial_nbr: None | str | Unset = UNSET
    rear_axle_mfr: None | str | Unset = UNSET
    rear_axle_model: None | str | Unset = UNSET
    rear_axle_serial_nbr: None | str | Unset = UNSET
    rear_axle_ratio: None | str | Unset = UNSET
    wheelbase: None | str | Unset = UNSET
    horsepower: None | str | Unset = UNSET
    suspension_typ: None | str | Unset = UNSET
    cab_config: None | str | Unset = UNSET
    fifth_wheel: None | str | Unset = UNSET
    engine_brake: None | str | Unset = UNSET
    sleeper: None | str | Unset = UNSET
    fuel_tank: None | str | Unset = UNSET
    ac_comp_serial_nbr: None | str | Unset = UNSET
    reefer: int | Unset = UNSET
    pto: int | Unset = UNSET
    apu: int | Unset = UNSET
    other: int | Unset = UNSET
    other_des: None | str | Unset = UNSET
    hrs_reefer: int | Unset = UNSET
    hrs_standby: int | Unset = UNSET
    hrs_pto: int | Unset = UNSET
    hrs_apu: int | Unset = UNSET
    hrs_other: int | Unset = UNSET
    date_dep_start: datetime.datetime | None | Unset = UNSET
    date_dep_end: datetime.datetime | None | Unset = UNSET
    amt_salvage: float | Unset = UNSET
    pct_note: float | Unset = UNSET
    date_note_start: datetime.datetime | None | Unset = UNSET
    date_note_end: datetime.datetime | None | Unset = UNSET
    amt_fuel_tax_rep: float | Unset = UNSET
    amt_prop_tax_fee: float | Unset = UNSET
    pct_ins_markup: float | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    not_id: int | Unset = UNSET
    unt_misc_1: None | str | Unset = UNSET
    unt_misc_2: None | str | Unset = UNSET
    unt_misc_3: None | str | Unset = UNSET
    unt_misc_4: None | str | Unset = UNSET
    unt_misc_5: None | str | Unset = UNSET
    unt_misc_6: None | str | Unset = UNSET
    unt_misc_7: None | str | Unset = UNSET
    unt_misc_8: None | str | Unset = UNSET
    unt_misc_9: None | str | Unset = UNSET
    unt_misc_10: None | str | Unset = UNSET
    unt_misc_11: None | str | Unset = UNSET
    unt_misc_12: None | str | Unset = UNSET
    unt_misc_13: None | str | Unset = UNSET
    unt_misc_14: None | str | Unset = UNSET
    unt_misc_15: None | str | Unset = UNSET
    unt_misc_16: None | str | Unset = UNSET
    unt_misc_17: None | str | Unset = UNSET
    unt_misc_18: None | str | Unset = UNSET
    unt_misc_19: None | str | Unset = UNSET
    unt_misc_20: None | str | Unset = UNSET
    unt_misc_21: None | str | Unset = UNSET
    unt_misc_22: None | str | Unset = UNSET
    unt_misc_23: None | str | Unset = UNSET
    unt_misc_24: None | str | Unset = UNSET
    unt_misc_25: None | str | Unset = UNSET
    unt_misc_26: None | str | Unset = UNSET
    unt_misc_27: None | str | Unset = UNSET
    unt_misc_28: None | str | Unset = UNSET
    unt_misc_29: None | str | Unset = UNSET
    unt_misc_30: None | str | Unset = UNSET
    unt_misc_31: None | str | Unset = UNSET
    unt_misc_32: None | str | Unset = UNSET
    unt_misc_33: None | str | Unset = UNSET
    unt_misc_34: None | str | Unset = UNSET
    unt_misc_35: None | str | Unset = UNSET
    unt_misc_36: None | str | Unset = UNSET
    unt_misc_37: None | str | Unset = UNSET
    unt_misc_38: None | str | Unset = UNSET
    unt_misc_39: None | str | Unset = UNSET
    unt_misc_40: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET
    vh_typ_des: None | str | Unset = UNSET
    features: None | str | Unset = UNSET
    availability: None | str | Unset = UNSET
    marketability_changed: int | None | Unset = UNSET
    loc_id_changed: int | None | Unset = UNSET
    typ_id_changed: int | None | Unset = UNSET
    has_depreciations: int | None | Unset = UNSET
    has_note_payments: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        vin: None | str | Unset
        if isinstance(self.vin, Unset):
            vin = UNSET
        else:
            vin = self.vin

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

        series: None | str | Unset
        if isinstance(self.series, Unset):
            series = UNSET
        else:
            series = self.series

        body_style: None | str | Unset
        if isinstance(self.body_style, Unset):
            body_style = UNSET
        else:
            body_style = self.body_style

        transmission: None | str | Unset
        if isinstance(self.transmission, Unset):
            transmission = UNSET
        else:
            transmission = self.transmission

        cylinders = self.cylinders

        hrs_engine = self.hrs_engine

        ext_color_code: None | str | Unset
        if isinstance(self.ext_color_code, Unset):
            ext_color_code = UNSET
        else:
            ext_color_code = self.ext_color_code

        ext_color: None | str | Unset
        if isinstance(self.ext_color, Unset):
            ext_color = UNSET
        else:
            ext_color = self.ext_color

        int_color_code: None | str | Unset
        if isinstance(self.int_color_code, Unset):
            int_color_code = UNSET
        else:
            int_color_code = self.int_color_code

        int_color: None | str | Unset
        if isinstance(self.int_color, Unset):
            int_color = UNSET
        else:
            int_color = self.int_color

        key_code_1: None | str | Unset
        if isinstance(self.key_code_1, Unset):
            key_code_1 = UNSET
        else:
            key_code_1 = self.key_code_1

        key_code_2: None | str | Unset
        if isinstance(self.key_code_2, Unset):
            key_code_2 = UNSET
        else:
            key_code_2 = self.key_code_2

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

        odom = self.odom

        odom_typ = self.odom_typ

        date_in_service: str | Unset = UNSET
        if not isinstance(self.date_in_service, Unset):
            date_in_service = self.date_in_service.isoformat()

        condition = self.condition

        typ_id: None | str | Unset
        if isinstance(self.typ_id, Unset):
            typ_id = UNSET
        else:
            typ_id = self.typ_id

        status = self.status

        status_notes: None | str | Unset
        if isinstance(self.status_notes, Unset):
            status_notes = UNSET
        else:
            status_notes = self.status_notes

        marketability = self.marketability

        amt_mfr_price = self.amt_mfr_price

        amt_mfr_cost = self.amt_mfr_cost

        amt_adj_price = self.amt_adj_price

        amt_adj_cost = self.amt_adj_cost

        amt_our_price = self.amt_our_price

        amt_our_cost = self.amt_our_cost

        amt_hold_back = self.amt_hold_back

        amt_rebate = self.amt_rebate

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

        date_receive: str | Unset = UNSET
        if not isinstance(self.date_receive, Unset):
            date_receive = self.date_receive.isoformat()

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

        date_count: str | Unset = UNSET
        if not isinstance(self.date_count, Unset):
            date_count = self.date_count.isoformat()

        count_emp_id: None | str | Unset
        if isinstance(self.count_emp_id, Unset):
            count_emp_id = UNSET
        else:
            count_emp_id = self.count_emp_id

        amt_dmv_fees = self.amt_dmv_fees

        amt_dmv_fees_next = self.amt_dmv_fees_next

        date_dmv_fees_expire: str | Unset = UNSET
        if not isinstance(self.date_dmv_fees_expire, Unset):
            date_dmv_fees_expire = self.date_dmv_fees_expire.isoformat()

        dmv_state: None | str | Unset
        if isinstance(self.dmv_state, Unset):
            dmv_state = UNSET
        else:
            dmv_state = self.dmv_state

        dmv_license: None | str | Unset
        if isinstance(self.dmv_license, Unset):
            dmv_license = UNSET
        else:
            dmv_license = self.dmv_license

        date_dmv_license_expire: str | Unset = UNSET
        if not isinstance(self.date_dmv_license_expire, Unset):
            date_dmv_license_expire = self.date_dmv_license_expire.isoformat()

        dmv_notes: None | str | Unset
        if isinstance(self.dmv_notes, Unset):
            dmv_notes = UNSET
        else:
            dmv_notes = self.dmv_notes

        gvwr = self.gvwr

        fleet_unt_id: None | str | Unset
        if isinstance(self.fleet_unt_id, Unset):
            fleet_unt_id = UNSET
        else:
            fleet_unt_id = self.fleet_unt_id

        engine_mfr: None | str | Unset
        if isinstance(self.engine_mfr, Unset):
            engine_mfr = UNSET
        else:
            engine_mfr = self.engine_mfr

        engine_model: None | str | Unset
        if isinstance(self.engine_model, Unset):
            engine_model = UNSET
        else:
            engine_model = self.engine_model

        engine_serial_nbr: None | str | Unset
        if isinstance(self.engine_serial_nbr, Unset):
            engine_serial_nbr = UNSET
        else:
            engine_serial_nbr = self.engine_serial_nbr

        trans_mfr: None | str | Unset
        if isinstance(self.trans_mfr, Unset):
            trans_mfr = UNSET
        else:
            trans_mfr = self.trans_mfr

        trans_model: None | str | Unset
        if isinstance(self.trans_model, Unset):
            trans_model = UNSET
        else:
            trans_model = self.trans_model

        trans_serial_nbr: None | str | Unset
        if isinstance(self.trans_serial_nbr, Unset):
            trans_serial_nbr = UNSET
        else:
            trans_serial_nbr = self.trans_serial_nbr

        front_axle_mfr: None | str | Unset
        if isinstance(self.front_axle_mfr, Unset):
            front_axle_mfr = UNSET
        else:
            front_axle_mfr = self.front_axle_mfr

        front_axle_model: None | str | Unset
        if isinstance(self.front_axle_model, Unset):
            front_axle_model = UNSET
        else:
            front_axle_model = self.front_axle_model

        front_axle_serial_nbr: None | str | Unset
        if isinstance(self.front_axle_serial_nbr, Unset):
            front_axle_serial_nbr = UNSET
        else:
            front_axle_serial_nbr = self.front_axle_serial_nbr

        rear_front_axle_mfr: None | str | Unset
        if isinstance(self.rear_front_axle_mfr, Unset):
            rear_front_axle_mfr = UNSET
        else:
            rear_front_axle_mfr = self.rear_front_axle_mfr

        rear_front_axle_model: None | str | Unset
        if isinstance(self.rear_front_axle_model, Unset):
            rear_front_axle_model = UNSET
        else:
            rear_front_axle_model = self.rear_front_axle_model

        rear_front_axle_serial_nbr: None | str | Unset
        if isinstance(self.rear_front_axle_serial_nbr, Unset):
            rear_front_axle_serial_nbr = UNSET
        else:
            rear_front_axle_serial_nbr = self.rear_front_axle_serial_nbr

        rear_axle_mfr: None | str | Unset
        if isinstance(self.rear_axle_mfr, Unset):
            rear_axle_mfr = UNSET
        else:
            rear_axle_mfr = self.rear_axle_mfr

        rear_axle_model: None | str | Unset
        if isinstance(self.rear_axle_model, Unset):
            rear_axle_model = UNSET
        else:
            rear_axle_model = self.rear_axle_model

        rear_axle_serial_nbr: None | str | Unset
        if isinstance(self.rear_axle_serial_nbr, Unset):
            rear_axle_serial_nbr = UNSET
        else:
            rear_axle_serial_nbr = self.rear_axle_serial_nbr

        rear_axle_ratio: None | str | Unset
        if isinstance(self.rear_axle_ratio, Unset):
            rear_axle_ratio = UNSET
        else:
            rear_axle_ratio = self.rear_axle_ratio

        wheelbase: None | str | Unset
        if isinstance(self.wheelbase, Unset):
            wheelbase = UNSET
        else:
            wheelbase = self.wheelbase

        horsepower: None | str | Unset
        if isinstance(self.horsepower, Unset):
            horsepower = UNSET
        else:
            horsepower = self.horsepower

        suspension_typ: None | str | Unset
        if isinstance(self.suspension_typ, Unset):
            suspension_typ = UNSET
        else:
            suspension_typ = self.suspension_typ

        cab_config: None | str | Unset
        if isinstance(self.cab_config, Unset):
            cab_config = UNSET
        else:
            cab_config = self.cab_config

        fifth_wheel: None | str | Unset
        if isinstance(self.fifth_wheel, Unset):
            fifth_wheel = UNSET
        else:
            fifth_wheel = self.fifth_wheel

        engine_brake: None | str | Unset
        if isinstance(self.engine_brake, Unset):
            engine_brake = UNSET
        else:
            engine_brake = self.engine_brake

        sleeper: None | str | Unset
        if isinstance(self.sleeper, Unset):
            sleeper = UNSET
        else:
            sleeper = self.sleeper

        fuel_tank: None | str | Unset
        if isinstance(self.fuel_tank, Unset):
            fuel_tank = UNSET
        else:
            fuel_tank = self.fuel_tank

        ac_comp_serial_nbr: None | str | Unset
        if isinstance(self.ac_comp_serial_nbr, Unset):
            ac_comp_serial_nbr = UNSET
        else:
            ac_comp_serial_nbr = self.ac_comp_serial_nbr

        reefer = self.reefer

        pto = self.pto

        apu = self.apu

        other = self.other

        other_des: None | str | Unset
        if isinstance(self.other_des, Unset):
            other_des = UNSET
        else:
            other_des = self.other_des

        hrs_reefer = self.hrs_reefer

        hrs_standby = self.hrs_standby

        hrs_pto = self.hrs_pto

        hrs_apu = self.hrs_apu

        hrs_other = self.hrs_other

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

        pct_note = self.pct_note

        date_note_start: None | str | Unset
        if isinstance(self.date_note_start, Unset):
            date_note_start = UNSET
        elif isinstance(self.date_note_start, datetime.datetime):
            date_note_start = self.date_note_start.isoformat()
        else:
            date_note_start = self.date_note_start

        date_note_end: None | str | Unset
        if isinstance(self.date_note_end, Unset):
            date_note_end = UNSET
        elif isinstance(self.date_note_end, datetime.datetime):
            date_note_end = self.date_note_end.isoformat()
        else:
            date_note_end = self.date_note_end

        amt_fuel_tax_rep = self.amt_fuel_tax_rep

        amt_prop_tax_fee = self.amt_prop_tax_fee

        pct_ins_markup = self.pct_ins_markup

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

        unt_misc_1: None | str | Unset
        if isinstance(self.unt_misc_1, Unset):
            unt_misc_1 = UNSET
        else:
            unt_misc_1 = self.unt_misc_1

        unt_misc_2: None | str | Unset
        if isinstance(self.unt_misc_2, Unset):
            unt_misc_2 = UNSET
        else:
            unt_misc_2 = self.unt_misc_2

        unt_misc_3: None | str | Unset
        if isinstance(self.unt_misc_3, Unset):
            unt_misc_3 = UNSET
        else:
            unt_misc_3 = self.unt_misc_3

        unt_misc_4: None | str | Unset
        if isinstance(self.unt_misc_4, Unset):
            unt_misc_4 = UNSET
        else:
            unt_misc_4 = self.unt_misc_4

        unt_misc_5: None | str | Unset
        if isinstance(self.unt_misc_5, Unset):
            unt_misc_5 = UNSET
        else:
            unt_misc_5 = self.unt_misc_5

        unt_misc_6: None | str | Unset
        if isinstance(self.unt_misc_6, Unset):
            unt_misc_6 = UNSET
        else:
            unt_misc_6 = self.unt_misc_6

        unt_misc_7: None | str | Unset
        if isinstance(self.unt_misc_7, Unset):
            unt_misc_7 = UNSET
        else:
            unt_misc_7 = self.unt_misc_7

        unt_misc_8: None | str | Unset
        if isinstance(self.unt_misc_8, Unset):
            unt_misc_8 = UNSET
        else:
            unt_misc_8 = self.unt_misc_8

        unt_misc_9: None | str | Unset
        if isinstance(self.unt_misc_9, Unset):
            unt_misc_9 = UNSET
        else:
            unt_misc_9 = self.unt_misc_9

        unt_misc_10: None | str | Unset
        if isinstance(self.unt_misc_10, Unset):
            unt_misc_10 = UNSET
        else:
            unt_misc_10 = self.unt_misc_10

        unt_misc_11: None | str | Unset
        if isinstance(self.unt_misc_11, Unset):
            unt_misc_11 = UNSET
        else:
            unt_misc_11 = self.unt_misc_11

        unt_misc_12: None | str | Unset
        if isinstance(self.unt_misc_12, Unset):
            unt_misc_12 = UNSET
        else:
            unt_misc_12 = self.unt_misc_12

        unt_misc_13: None | str | Unset
        if isinstance(self.unt_misc_13, Unset):
            unt_misc_13 = UNSET
        else:
            unt_misc_13 = self.unt_misc_13

        unt_misc_14: None | str | Unset
        if isinstance(self.unt_misc_14, Unset):
            unt_misc_14 = UNSET
        else:
            unt_misc_14 = self.unt_misc_14

        unt_misc_15: None | str | Unset
        if isinstance(self.unt_misc_15, Unset):
            unt_misc_15 = UNSET
        else:
            unt_misc_15 = self.unt_misc_15

        unt_misc_16: None | str | Unset
        if isinstance(self.unt_misc_16, Unset):
            unt_misc_16 = UNSET
        else:
            unt_misc_16 = self.unt_misc_16

        unt_misc_17: None | str | Unset
        if isinstance(self.unt_misc_17, Unset):
            unt_misc_17 = UNSET
        else:
            unt_misc_17 = self.unt_misc_17

        unt_misc_18: None | str | Unset
        if isinstance(self.unt_misc_18, Unset):
            unt_misc_18 = UNSET
        else:
            unt_misc_18 = self.unt_misc_18

        unt_misc_19: None | str | Unset
        if isinstance(self.unt_misc_19, Unset):
            unt_misc_19 = UNSET
        else:
            unt_misc_19 = self.unt_misc_19

        unt_misc_20: None | str | Unset
        if isinstance(self.unt_misc_20, Unset):
            unt_misc_20 = UNSET
        else:
            unt_misc_20 = self.unt_misc_20

        unt_misc_21: None | str | Unset
        if isinstance(self.unt_misc_21, Unset):
            unt_misc_21 = UNSET
        else:
            unt_misc_21 = self.unt_misc_21

        unt_misc_22: None | str | Unset
        if isinstance(self.unt_misc_22, Unset):
            unt_misc_22 = UNSET
        else:
            unt_misc_22 = self.unt_misc_22

        unt_misc_23: None | str | Unset
        if isinstance(self.unt_misc_23, Unset):
            unt_misc_23 = UNSET
        else:
            unt_misc_23 = self.unt_misc_23

        unt_misc_24: None | str | Unset
        if isinstance(self.unt_misc_24, Unset):
            unt_misc_24 = UNSET
        else:
            unt_misc_24 = self.unt_misc_24

        unt_misc_25: None | str | Unset
        if isinstance(self.unt_misc_25, Unset):
            unt_misc_25 = UNSET
        else:
            unt_misc_25 = self.unt_misc_25

        unt_misc_26: None | str | Unset
        if isinstance(self.unt_misc_26, Unset):
            unt_misc_26 = UNSET
        else:
            unt_misc_26 = self.unt_misc_26

        unt_misc_27: None | str | Unset
        if isinstance(self.unt_misc_27, Unset):
            unt_misc_27 = UNSET
        else:
            unt_misc_27 = self.unt_misc_27

        unt_misc_28: None | str | Unset
        if isinstance(self.unt_misc_28, Unset):
            unt_misc_28 = UNSET
        else:
            unt_misc_28 = self.unt_misc_28

        unt_misc_29: None | str | Unset
        if isinstance(self.unt_misc_29, Unset):
            unt_misc_29 = UNSET
        else:
            unt_misc_29 = self.unt_misc_29

        unt_misc_30: None | str | Unset
        if isinstance(self.unt_misc_30, Unset):
            unt_misc_30 = UNSET
        else:
            unt_misc_30 = self.unt_misc_30

        unt_misc_31: None | str | Unset
        if isinstance(self.unt_misc_31, Unset):
            unt_misc_31 = UNSET
        else:
            unt_misc_31 = self.unt_misc_31

        unt_misc_32: None | str | Unset
        if isinstance(self.unt_misc_32, Unset):
            unt_misc_32 = UNSET
        else:
            unt_misc_32 = self.unt_misc_32

        unt_misc_33: None | str | Unset
        if isinstance(self.unt_misc_33, Unset):
            unt_misc_33 = UNSET
        else:
            unt_misc_33 = self.unt_misc_33

        unt_misc_34: None | str | Unset
        if isinstance(self.unt_misc_34, Unset):
            unt_misc_34 = UNSET
        else:
            unt_misc_34 = self.unt_misc_34

        unt_misc_35: None | str | Unset
        if isinstance(self.unt_misc_35, Unset):
            unt_misc_35 = UNSET
        else:
            unt_misc_35 = self.unt_misc_35

        unt_misc_36: None | str | Unset
        if isinstance(self.unt_misc_36, Unset):
            unt_misc_36 = UNSET
        else:
            unt_misc_36 = self.unt_misc_36

        unt_misc_37: None | str | Unset
        if isinstance(self.unt_misc_37, Unset):
            unt_misc_37 = UNSET
        else:
            unt_misc_37 = self.unt_misc_37

        unt_misc_38: None | str | Unset
        if isinstance(self.unt_misc_38, Unset):
            unt_misc_38 = UNSET
        else:
            unt_misc_38 = self.unt_misc_38

        unt_misc_39: None | str | Unset
        if isinstance(self.unt_misc_39, Unset):
            unt_misc_39 = UNSET
        else:
            unt_misc_39 = self.unt_misc_39

        unt_misc_40: None | str | Unset
        if isinstance(self.unt_misc_40, Unset):
            unt_misc_40 = UNSET
        else:
            unt_misc_40 = self.unt_misc_40

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        vh_typ_des: None | str | Unset
        if isinstance(self.vh_typ_des, Unset):
            vh_typ_des = UNSET
        else:
            vh_typ_des = self.vh_typ_des

        features: None | str | Unset
        if isinstance(self.features, Unset):
            features = UNSET
        else:
            features = self.features

        availability: None | str | Unset
        if isinstance(self.availability, Unset):
            availability = UNSET
        else:
            availability = self.availability

        marketability_changed: int | None | Unset
        if isinstance(self.marketability_changed, Unset):
            marketability_changed = UNSET
        else:
            marketability_changed = self.marketability_changed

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

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if vin is not UNSET:
            field_dict["Vin"] = vin
        if make is not UNSET:
            field_dict["Make"] = make
        if model is not UNSET:
            field_dict["Model"] = model
        if model_nbr is not UNSET:
            field_dict["ModelNbr"] = model_nbr
        if model_year is not UNSET:
            field_dict["ModelYear"] = model_year
        if series is not UNSET:
            field_dict["Series"] = series
        if body_style is not UNSET:
            field_dict["BodyStyle"] = body_style
        if transmission is not UNSET:
            field_dict["Transmission"] = transmission
        if cylinders is not UNSET:
            field_dict["Cylinders"] = cylinders
        if hrs_engine is not UNSET:
            field_dict["HrsEngine"] = hrs_engine
        if ext_color_code is not UNSET:
            field_dict["ExtColorCode"] = ext_color_code
        if ext_color is not UNSET:
            field_dict["ExtColor"] = ext_color
        if int_color_code is not UNSET:
            field_dict["IntColorCode"] = int_color_code
        if int_color is not UNSET:
            field_dict["IntColor"] = int_color
        if key_code_1 is not UNSET:
            field_dict["KeyCode1"] = key_code_1
        if key_code_2 is not UNSET:
            field_dict["KeyCode2"] = key_code_2
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if cus_name is not UNSET:
            field_dict["CusName"] = cus_name
        if odom is not UNSET:
            field_dict["Odom"] = odom
        if odom_typ is not UNSET:
            field_dict["OdomTyp"] = odom_typ
        if date_in_service is not UNSET:
            field_dict["DateInService"] = date_in_service
        if condition is not UNSET:
            field_dict["Condition"] = condition
        if typ_id is not UNSET:
            field_dict["TypId"] = typ_id
        if status is not UNSET:
            field_dict["Status"] = status
        if status_notes is not UNSET:
            field_dict["StatusNotes"] = status_notes
        if marketability is not UNSET:
            field_dict["Marketability"] = marketability
        if amt_mfr_price is not UNSET:
            field_dict["AmtMfrPrice"] = amt_mfr_price
        if amt_mfr_cost is not UNSET:
            field_dict["AmtMfrCost"] = amt_mfr_cost
        if amt_adj_price is not UNSET:
            field_dict["AmtAdjPrice"] = amt_adj_price
        if amt_adj_cost is not UNSET:
            field_dict["AmtAdjCost"] = amt_adj_cost
        if amt_our_price is not UNSET:
            field_dict["AmtOurPrice"] = amt_our_price
        if amt_our_cost is not UNSET:
            field_dict["AmtOurCost"] = amt_our_cost
        if amt_hold_back is not UNSET:
            field_dict["AmtHoldBack"] = amt_hold_back
        if amt_rebate is not UNSET:
            field_dict["AmtRebate"] = amt_rebate
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if loc_id is not UNSET:
            field_dict["LocId"] = loc_id
        if date_receive is not UNSET:
            field_dict["DateReceive"] = date_receive
        if pur_emp_id is not UNSET:
            field_dict["PurEmpId"] = pur_emp_id
        if pur_ven_id is not UNSET:
            field_dict["PurVenId"] = pur_ven_id
        if date_count is not UNSET:
            field_dict["DateCount"] = date_count
        if count_emp_id is not UNSET:
            field_dict["CountEmpId"] = count_emp_id
        if amt_dmv_fees is not UNSET:
            field_dict["AmtDMVFees"] = amt_dmv_fees
        if amt_dmv_fees_next is not UNSET:
            field_dict["AmtDMVFeesNext"] = amt_dmv_fees_next
        if date_dmv_fees_expire is not UNSET:
            field_dict["DateDMVFeesExpire"] = date_dmv_fees_expire
        if dmv_state is not UNSET:
            field_dict["DMVState"] = dmv_state
        if dmv_license is not UNSET:
            field_dict["DMVLicense"] = dmv_license
        if date_dmv_license_expire is not UNSET:
            field_dict["DateDMVLicenseExpire"] = date_dmv_license_expire
        if dmv_notes is not UNSET:
            field_dict["DMVNotes"] = dmv_notes
        if gvwr is not UNSET:
            field_dict["GVWR"] = gvwr
        if fleet_unt_id is not UNSET:
            field_dict["FleetUntId"] = fleet_unt_id
        if engine_mfr is not UNSET:
            field_dict["EngineMfr"] = engine_mfr
        if engine_model is not UNSET:
            field_dict["EngineModel"] = engine_model
        if engine_serial_nbr is not UNSET:
            field_dict["EngineSerialNbr"] = engine_serial_nbr
        if trans_mfr is not UNSET:
            field_dict["TransMfr"] = trans_mfr
        if trans_model is not UNSET:
            field_dict["TransModel"] = trans_model
        if trans_serial_nbr is not UNSET:
            field_dict["TransSerialNbr"] = trans_serial_nbr
        if front_axle_mfr is not UNSET:
            field_dict["FrontAxleMfr"] = front_axle_mfr
        if front_axle_model is not UNSET:
            field_dict["FrontAxleModel"] = front_axle_model
        if front_axle_serial_nbr is not UNSET:
            field_dict["FrontAxleSerialNbr"] = front_axle_serial_nbr
        if rear_front_axle_mfr is not UNSET:
            field_dict["RearFrontAxleMfr"] = rear_front_axle_mfr
        if rear_front_axle_model is not UNSET:
            field_dict["RearFrontAxleModel"] = rear_front_axle_model
        if rear_front_axle_serial_nbr is not UNSET:
            field_dict["RearFrontAxleSerialNbr"] = rear_front_axle_serial_nbr
        if rear_axle_mfr is not UNSET:
            field_dict["RearAxleMfr"] = rear_axle_mfr
        if rear_axle_model is not UNSET:
            field_dict["RearAxleModel"] = rear_axle_model
        if rear_axle_serial_nbr is not UNSET:
            field_dict["RearAxleSerialNbr"] = rear_axle_serial_nbr
        if rear_axle_ratio is not UNSET:
            field_dict["RearAxleRatio"] = rear_axle_ratio
        if wheelbase is not UNSET:
            field_dict["Wheelbase"] = wheelbase
        if horsepower is not UNSET:
            field_dict["Horsepower"] = horsepower
        if suspension_typ is not UNSET:
            field_dict["SuspensionTyp"] = suspension_typ
        if cab_config is not UNSET:
            field_dict["CabConfig"] = cab_config
        if fifth_wheel is not UNSET:
            field_dict["FifthWheel"] = fifth_wheel
        if engine_brake is not UNSET:
            field_dict["EngineBrake"] = engine_brake
        if sleeper is not UNSET:
            field_dict["Sleeper"] = sleeper
        if fuel_tank is not UNSET:
            field_dict["FuelTank"] = fuel_tank
        if ac_comp_serial_nbr is not UNSET:
            field_dict["ACCompSerialNbr"] = ac_comp_serial_nbr
        if reefer is not UNSET:
            field_dict["Reefer"] = reefer
        if pto is not UNSET:
            field_dict["PTO"] = pto
        if apu is not UNSET:
            field_dict["APU"] = apu
        if other is not UNSET:
            field_dict["Other"] = other
        if other_des is not UNSET:
            field_dict["OtherDes"] = other_des
        if hrs_reefer is not UNSET:
            field_dict["HrsReefer"] = hrs_reefer
        if hrs_standby is not UNSET:
            field_dict["HrsStandby"] = hrs_standby
        if hrs_pto is not UNSET:
            field_dict["HrsPTO"] = hrs_pto
        if hrs_apu is not UNSET:
            field_dict["HrsAPU"] = hrs_apu
        if hrs_other is not UNSET:
            field_dict["HrsOther"] = hrs_other
        if date_dep_start is not UNSET:
            field_dict["DateDepStart"] = date_dep_start
        if date_dep_end is not UNSET:
            field_dict["DateDepEnd"] = date_dep_end
        if amt_salvage is not UNSET:
            field_dict["AmtSalvage"] = amt_salvage
        if pct_note is not UNSET:
            field_dict["PctNote"] = pct_note
        if date_note_start is not UNSET:
            field_dict["DateNoteStart"] = date_note_start
        if date_note_end is not UNSET:
            field_dict["DateNoteEnd"] = date_note_end
        if amt_fuel_tax_rep is not UNSET:
            field_dict["AmtFuelTaxRep"] = amt_fuel_tax_rep
        if amt_prop_tax_fee is not UNSET:
            field_dict["AmtPropTaxFee"] = amt_prop_tax_fee
        if pct_ins_markup is not UNSET:
            field_dict["PctInsMarkup"] = pct_ins_markup
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if not_id is not UNSET:
            field_dict["NotId"] = not_id
        if unt_misc_1 is not UNSET:
            field_dict["UntMisc1"] = unt_misc_1
        if unt_misc_2 is not UNSET:
            field_dict["UntMisc2"] = unt_misc_2
        if unt_misc_3 is not UNSET:
            field_dict["UntMisc3"] = unt_misc_3
        if unt_misc_4 is not UNSET:
            field_dict["UntMisc4"] = unt_misc_4
        if unt_misc_5 is not UNSET:
            field_dict["UntMisc5"] = unt_misc_5
        if unt_misc_6 is not UNSET:
            field_dict["UntMisc6"] = unt_misc_6
        if unt_misc_7 is not UNSET:
            field_dict["UntMisc7"] = unt_misc_7
        if unt_misc_8 is not UNSET:
            field_dict["UntMisc8"] = unt_misc_8
        if unt_misc_9 is not UNSET:
            field_dict["UntMisc9"] = unt_misc_9
        if unt_misc_10 is not UNSET:
            field_dict["UntMisc10"] = unt_misc_10
        if unt_misc_11 is not UNSET:
            field_dict["UntMisc11"] = unt_misc_11
        if unt_misc_12 is not UNSET:
            field_dict["UntMisc12"] = unt_misc_12
        if unt_misc_13 is not UNSET:
            field_dict["UntMisc13"] = unt_misc_13
        if unt_misc_14 is not UNSET:
            field_dict["UntMisc14"] = unt_misc_14
        if unt_misc_15 is not UNSET:
            field_dict["UntMisc15"] = unt_misc_15
        if unt_misc_16 is not UNSET:
            field_dict["UntMisc16"] = unt_misc_16
        if unt_misc_17 is not UNSET:
            field_dict["UntMisc17"] = unt_misc_17
        if unt_misc_18 is not UNSET:
            field_dict["UntMisc18"] = unt_misc_18
        if unt_misc_19 is not UNSET:
            field_dict["UntMisc19"] = unt_misc_19
        if unt_misc_20 is not UNSET:
            field_dict["UntMisc20"] = unt_misc_20
        if unt_misc_21 is not UNSET:
            field_dict["UntMisc21"] = unt_misc_21
        if unt_misc_22 is not UNSET:
            field_dict["UntMisc22"] = unt_misc_22
        if unt_misc_23 is not UNSET:
            field_dict["UntMisc23"] = unt_misc_23
        if unt_misc_24 is not UNSET:
            field_dict["UntMisc24"] = unt_misc_24
        if unt_misc_25 is not UNSET:
            field_dict["UntMisc25"] = unt_misc_25
        if unt_misc_26 is not UNSET:
            field_dict["UntMisc26"] = unt_misc_26
        if unt_misc_27 is not UNSET:
            field_dict["UntMisc27"] = unt_misc_27
        if unt_misc_28 is not UNSET:
            field_dict["UntMisc28"] = unt_misc_28
        if unt_misc_29 is not UNSET:
            field_dict["UntMisc29"] = unt_misc_29
        if unt_misc_30 is not UNSET:
            field_dict["UntMisc30"] = unt_misc_30
        if unt_misc_31 is not UNSET:
            field_dict["UntMisc31"] = unt_misc_31
        if unt_misc_32 is not UNSET:
            field_dict["UntMisc32"] = unt_misc_32
        if unt_misc_33 is not UNSET:
            field_dict["UntMisc33"] = unt_misc_33
        if unt_misc_34 is not UNSET:
            field_dict["UntMisc34"] = unt_misc_34
        if unt_misc_35 is not UNSET:
            field_dict["UntMisc35"] = unt_misc_35
        if unt_misc_36 is not UNSET:
            field_dict["UntMisc36"] = unt_misc_36
        if unt_misc_37 is not UNSET:
            field_dict["UntMisc37"] = unt_misc_37
        if unt_misc_38 is not UNSET:
            field_dict["UntMisc38"] = unt_misc_38
        if unt_misc_39 is not UNSET:
            field_dict["UntMisc39"] = unt_misc_39
        if unt_misc_40 is not UNSET:
            field_dict["UntMisc40"] = unt_misc_40
        if ts is not UNSET:
            field_dict["TS"] = ts
        if vh_typ_des is not UNSET:
            field_dict["VhTypDes"] = vh_typ_des
        if features is not UNSET:
            field_dict["Features"] = features
        if availability is not UNSET:
            field_dict["Availability"] = availability
        if marketability_changed is not UNSET:
            field_dict["MarketabilityChanged"] = marketability_changed
        if loc_id_changed is not UNSET:
            field_dict["LocIdChanged"] = loc_id_changed
        if typ_id_changed is not UNSET:
            field_dict["TypIdChanged"] = typ_id_changed
        if has_depreciations is not UNSET:
            field_dict["HasDepreciations"] = has_depreciations
        if has_note_payments is not UNSET:
            field_dict["HasNotePayments"] = has_note_payments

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

        def _parse_vin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vin = _parse_vin(d.pop("Vin", UNSET))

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

        def _parse_series(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        series = _parse_series(d.pop("Series", UNSET))

        def _parse_body_style(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        body_style = _parse_body_style(d.pop("BodyStyle", UNSET))

        def _parse_transmission(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        transmission = _parse_transmission(d.pop("Transmission", UNSET))

        cylinders = d.pop("Cylinders", UNSET)

        hrs_engine = d.pop("HrsEngine", UNSET)

        def _parse_ext_color_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ext_color_code = _parse_ext_color_code(d.pop("ExtColorCode", UNSET))

        def _parse_ext_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ext_color = _parse_ext_color(d.pop("ExtColor", UNSET))

        def _parse_int_color_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        int_color_code = _parse_int_color_code(d.pop("IntColorCode", UNSET))

        def _parse_int_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        int_color = _parse_int_color(d.pop("IntColor", UNSET))

        def _parse_key_code_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key_code_1 = _parse_key_code_1(d.pop("KeyCode1", UNSET))

        def _parse_key_code_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key_code_2 = _parse_key_code_2(d.pop("KeyCode2", UNSET))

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

        odom = d.pop("Odom", UNSET)

        odom_typ = d.pop("OdomTyp", UNSET)

        _date_in_service = d.pop("DateInService", UNSET)
        date_in_service: datetime.datetime | Unset
        if isinstance(_date_in_service, Unset):
            date_in_service = UNSET
        else:
            date_in_service = isoparse(_date_in_service)

        condition = d.pop("Condition", UNSET)

        def _parse_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        typ_id = _parse_typ_id(d.pop("TypId", UNSET))

        status = d.pop("Status", UNSET)

        def _parse_status_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_notes = _parse_status_notes(d.pop("StatusNotes", UNSET))

        marketability = d.pop("Marketability", UNSET)

        amt_mfr_price = d.pop("AmtMfrPrice", UNSET)

        amt_mfr_cost = d.pop("AmtMfrCost", UNSET)

        amt_adj_price = d.pop("AmtAdjPrice", UNSET)

        amt_adj_cost = d.pop("AmtAdjCost", UNSET)

        amt_our_price = d.pop("AmtOurPrice", UNSET)

        amt_our_cost = d.pop("AmtOurCost", UNSET)

        amt_hold_back = d.pop("AmtHoldBack", UNSET)

        amt_rebate = d.pop("AmtRebate", UNSET)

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

        _date_receive = d.pop("DateReceive", UNSET)
        date_receive: datetime.datetime | Unset
        if isinstance(_date_receive, Unset):
            date_receive = UNSET
        else:
            date_receive = isoparse(_date_receive)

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

        _date_count = d.pop("DateCount", UNSET)
        date_count: datetime.datetime | Unset
        if isinstance(_date_count, Unset):
            date_count = UNSET
        else:
            date_count = isoparse(_date_count)

        def _parse_count_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        count_emp_id = _parse_count_emp_id(d.pop("CountEmpId", UNSET))

        amt_dmv_fees = d.pop("AmtDMVFees", UNSET)

        amt_dmv_fees_next = d.pop("AmtDMVFeesNext", UNSET)

        _date_dmv_fees_expire = d.pop("DateDMVFeesExpire", UNSET)
        date_dmv_fees_expire: datetime.datetime | Unset
        if isinstance(_date_dmv_fees_expire, Unset):
            date_dmv_fees_expire = UNSET
        else:
            date_dmv_fees_expire = isoparse(_date_dmv_fees_expire)

        def _parse_dmv_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dmv_state = _parse_dmv_state(d.pop("DMVState", UNSET))

        def _parse_dmv_license(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dmv_license = _parse_dmv_license(d.pop("DMVLicense", UNSET))

        _date_dmv_license_expire = d.pop("DateDMVLicenseExpire", UNSET)
        date_dmv_license_expire: datetime.datetime | Unset
        if isinstance(_date_dmv_license_expire, Unset):
            date_dmv_license_expire = UNSET
        else:
            date_dmv_license_expire = isoparse(_date_dmv_license_expire)

        def _parse_dmv_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dmv_notes = _parse_dmv_notes(d.pop("DMVNotes", UNSET))

        gvwr = d.pop("GVWR", UNSET)

        def _parse_fleet_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fleet_unt_id = _parse_fleet_unt_id(d.pop("FleetUntId", UNSET))

        def _parse_engine_mfr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        engine_mfr = _parse_engine_mfr(d.pop("EngineMfr", UNSET))

        def _parse_engine_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        engine_model = _parse_engine_model(d.pop("EngineModel", UNSET))

        def _parse_engine_serial_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        engine_serial_nbr = _parse_engine_serial_nbr(d.pop("EngineSerialNbr", UNSET))

        def _parse_trans_mfr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trans_mfr = _parse_trans_mfr(d.pop("TransMfr", UNSET))

        def _parse_trans_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trans_model = _parse_trans_model(d.pop("TransModel", UNSET))

        def _parse_trans_serial_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trans_serial_nbr = _parse_trans_serial_nbr(d.pop("TransSerialNbr", UNSET))

        def _parse_front_axle_mfr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        front_axle_mfr = _parse_front_axle_mfr(d.pop("FrontAxleMfr", UNSET))

        def _parse_front_axle_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        front_axle_model = _parse_front_axle_model(d.pop("FrontAxleModel", UNSET))

        def _parse_front_axle_serial_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        front_axle_serial_nbr = _parse_front_axle_serial_nbr(d.pop("FrontAxleSerialNbr", UNSET))

        def _parse_rear_front_axle_mfr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rear_front_axle_mfr = _parse_rear_front_axle_mfr(d.pop("RearFrontAxleMfr", UNSET))

        def _parse_rear_front_axle_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rear_front_axle_model = _parse_rear_front_axle_model(d.pop("RearFrontAxleModel", UNSET))

        def _parse_rear_front_axle_serial_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rear_front_axle_serial_nbr = _parse_rear_front_axle_serial_nbr(d.pop("RearFrontAxleSerialNbr", UNSET))

        def _parse_rear_axle_mfr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rear_axle_mfr = _parse_rear_axle_mfr(d.pop("RearAxleMfr", UNSET))

        def _parse_rear_axle_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rear_axle_model = _parse_rear_axle_model(d.pop("RearAxleModel", UNSET))

        def _parse_rear_axle_serial_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rear_axle_serial_nbr = _parse_rear_axle_serial_nbr(d.pop("RearAxleSerialNbr", UNSET))

        def _parse_rear_axle_ratio(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rear_axle_ratio = _parse_rear_axle_ratio(d.pop("RearAxleRatio", UNSET))

        def _parse_wheelbase(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wheelbase = _parse_wheelbase(d.pop("Wheelbase", UNSET))

        def _parse_horsepower(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        horsepower = _parse_horsepower(d.pop("Horsepower", UNSET))

        def _parse_suspension_typ(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        suspension_typ = _parse_suspension_typ(d.pop("SuspensionTyp", UNSET))

        def _parse_cab_config(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cab_config = _parse_cab_config(d.pop("CabConfig", UNSET))

        def _parse_fifth_wheel(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fifth_wheel = _parse_fifth_wheel(d.pop("FifthWheel", UNSET))

        def _parse_engine_brake(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        engine_brake = _parse_engine_brake(d.pop("EngineBrake", UNSET))

        def _parse_sleeper(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sleeper = _parse_sleeper(d.pop("Sleeper", UNSET))

        def _parse_fuel_tank(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fuel_tank = _parse_fuel_tank(d.pop("FuelTank", UNSET))

        def _parse_ac_comp_serial_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ac_comp_serial_nbr = _parse_ac_comp_serial_nbr(d.pop("ACCompSerialNbr", UNSET))

        reefer = d.pop("Reefer", UNSET)

        pto = d.pop("PTO", UNSET)

        apu = d.pop("APU", UNSET)

        other = d.pop("Other", UNSET)

        def _parse_other_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        other_des = _parse_other_des(d.pop("OtherDes", UNSET))

        hrs_reefer = d.pop("HrsReefer", UNSET)

        hrs_standby = d.pop("HrsStandby", UNSET)

        hrs_pto = d.pop("HrsPTO", UNSET)

        hrs_apu = d.pop("HrsAPU", UNSET)

        hrs_other = d.pop("HrsOther", UNSET)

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

        pct_note = d.pop("PctNote", UNSET)

        def _parse_date_note_start(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_note_start_type_0 = isoparse(data)

                return date_note_start_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_note_start = _parse_date_note_start(d.pop("DateNoteStart", UNSET))

        def _parse_date_note_end(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_note_end_type_0 = isoparse(data)

                return date_note_end_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_note_end = _parse_date_note_end(d.pop("DateNoteEnd", UNSET))

        amt_fuel_tax_rep = d.pop("AmtFuelTaxRep", UNSET)

        amt_prop_tax_fee = d.pop("AmtPropTaxFee", UNSET)

        pct_ins_markup = d.pop("PctInsMarkup", UNSET)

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

        def _parse_unt_misc_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_1 = _parse_unt_misc_1(d.pop("UntMisc1", UNSET))

        def _parse_unt_misc_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_2 = _parse_unt_misc_2(d.pop("UntMisc2", UNSET))

        def _parse_unt_misc_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_3 = _parse_unt_misc_3(d.pop("UntMisc3", UNSET))

        def _parse_unt_misc_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_4 = _parse_unt_misc_4(d.pop("UntMisc4", UNSET))

        def _parse_unt_misc_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_5 = _parse_unt_misc_5(d.pop("UntMisc5", UNSET))

        def _parse_unt_misc_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_6 = _parse_unt_misc_6(d.pop("UntMisc6", UNSET))

        def _parse_unt_misc_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_7 = _parse_unt_misc_7(d.pop("UntMisc7", UNSET))

        def _parse_unt_misc_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_8 = _parse_unt_misc_8(d.pop("UntMisc8", UNSET))

        def _parse_unt_misc_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_9 = _parse_unt_misc_9(d.pop("UntMisc9", UNSET))

        def _parse_unt_misc_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_10 = _parse_unt_misc_10(d.pop("UntMisc10", UNSET))

        def _parse_unt_misc_11(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_11 = _parse_unt_misc_11(d.pop("UntMisc11", UNSET))

        def _parse_unt_misc_12(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_12 = _parse_unt_misc_12(d.pop("UntMisc12", UNSET))

        def _parse_unt_misc_13(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_13 = _parse_unt_misc_13(d.pop("UntMisc13", UNSET))

        def _parse_unt_misc_14(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_14 = _parse_unt_misc_14(d.pop("UntMisc14", UNSET))

        def _parse_unt_misc_15(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_15 = _parse_unt_misc_15(d.pop("UntMisc15", UNSET))

        def _parse_unt_misc_16(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_16 = _parse_unt_misc_16(d.pop("UntMisc16", UNSET))

        def _parse_unt_misc_17(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_17 = _parse_unt_misc_17(d.pop("UntMisc17", UNSET))

        def _parse_unt_misc_18(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_18 = _parse_unt_misc_18(d.pop("UntMisc18", UNSET))

        def _parse_unt_misc_19(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_19 = _parse_unt_misc_19(d.pop("UntMisc19", UNSET))

        def _parse_unt_misc_20(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_20 = _parse_unt_misc_20(d.pop("UntMisc20", UNSET))

        def _parse_unt_misc_21(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_21 = _parse_unt_misc_21(d.pop("UntMisc21", UNSET))

        def _parse_unt_misc_22(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_22 = _parse_unt_misc_22(d.pop("UntMisc22", UNSET))

        def _parse_unt_misc_23(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_23 = _parse_unt_misc_23(d.pop("UntMisc23", UNSET))

        def _parse_unt_misc_24(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_24 = _parse_unt_misc_24(d.pop("UntMisc24", UNSET))

        def _parse_unt_misc_25(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_25 = _parse_unt_misc_25(d.pop("UntMisc25", UNSET))

        def _parse_unt_misc_26(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_26 = _parse_unt_misc_26(d.pop("UntMisc26", UNSET))

        def _parse_unt_misc_27(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_27 = _parse_unt_misc_27(d.pop("UntMisc27", UNSET))

        def _parse_unt_misc_28(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_28 = _parse_unt_misc_28(d.pop("UntMisc28", UNSET))

        def _parse_unt_misc_29(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_29 = _parse_unt_misc_29(d.pop("UntMisc29", UNSET))

        def _parse_unt_misc_30(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_30 = _parse_unt_misc_30(d.pop("UntMisc30", UNSET))

        def _parse_unt_misc_31(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_31 = _parse_unt_misc_31(d.pop("UntMisc31", UNSET))

        def _parse_unt_misc_32(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_32 = _parse_unt_misc_32(d.pop("UntMisc32", UNSET))

        def _parse_unt_misc_33(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_33 = _parse_unt_misc_33(d.pop("UntMisc33", UNSET))

        def _parse_unt_misc_34(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_34 = _parse_unt_misc_34(d.pop("UntMisc34", UNSET))

        def _parse_unt_misc_35(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_35 = _parse_unt_misc_35(d.pop("UntMisc35", UNSET))

        def _parse_unt_misc_36(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_36 = _parse_unt_misc_36(d.pop("UntMisc36", UNSET))

        def _parse_unt_misc_37(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_37 = _parse_unt_misc_37(d.pop("UntMisc37", UNSET))

        def _parse_unt_misc_38(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_38 = _parse_unt_misc_38(d.pop("UntMisc38", UNSET))

        def _parse_unt_misc_39(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_39 = _parse_unt_misc_39(d.pop("UntMisc39", UNSET))

        def _parse_unt_misc_40(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_40 = _parse_unt_misc_40(d.pop("UntMisc40", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        def _parse_vh_typ_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vh_typ_des = _parse_vh_typ_des(d.pop("VhTypDes", UNSET))

        def _parse_features(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        features = _parse_features(d.pop("Features", UNSET))

        def _parse_availability(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        availability = _parse_availability(d.pop("Availability", UNSET))

        def _parse_marketability_changed(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        marketability_changed = _parse_marketability_changed(d.pop("MarketabilityChanged", UNSET))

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

        psapiamvhvindash = cls(
            unt_id=unt_id,
            vin=vin,
            make=make,
            model=model,
            model_nbr=model_nbr,
            model_year=model_year,
            series=series,
            body_style=body_style,
            transmission=transmission,
            cylinders=cylinders,
            hrs_engine=hrs_engine,
            ext_color_code=ext_color_code,
            ext_color=ext_color,
            int_color_code=int_color_code,
            int_color=int_color,
            key_code_1=key_code_1,
            key_code_2=key_code_2,
            cus_id=cus_id,
            cus_name=cus_name,
            odom=odom,
            odom_typ=odom_typ,
            date_in_service=date_in_service,
            condition=condition,
            typ_id=typ_id,
            status=status,
            status_notes=status_notes,
            marketability=marketability,
            amt_mfr_price=amt_mfr_price,
            amt_mfr_cost=amt_mfr_cost,
            amt_adj_price=amt_adj_price,
            amt_adj_cost=amt_adj_cost,
            amt_our_price=amt_our_price,
            amt_our_cost=amt_our_cost,
            amt_hold_back=amt_hold_back,
            amt_rebate=amt_rebate,
            brn_id=brn_id,
            loc_id=loc_id,
            date_receive=date_receive,
            pur_emp_id=pur_emp_id,
            pur_ven_id=pur_ven_id,
            date_count=date_count,
            count_emp_id=count_emp_id,
            amt_dmv_fees=amt_dmv_fees,
            amt_dmv_fees_next=amt_dmv_fees_next,
            date_dmv_fees_expire=date_dmv_fees_expire,
            dmv_state=dmv_state,
            dmv_license=dmv_license,
            date_dmv_license_expire=date_dmv_license_expire,
            dmv_notes=dmv_notes,
            gvwr=gvwr,
            fleet_unt_id=fleet_unt_id,
            engine_mfr=engine_mfr,
            engine_model=engine_model,
            engine_serial_nbr=engine_serial_nbr,
            trans_mfr=trans_mfr,
            trans_model=trans_model,
            trans_serial_nbr=trans_serial_nbr,
            front_axle_mfr=front_axle_mfr,
            front_axle_model=front_axle_model,
            front_axle_serial_nbr=front_axle_serial_nbr,
            rear_front_axle_mfr=rear_front_axle_mfr,
            rear_front_axle_model=rear_front_axle_model,
            rear_front_axle_serial_nbr=rear_front_axle_serial_nbr,
            rear_axle_mfr=rear_axle_mfr,
            rear_axle_model=rear_axle_model,
            rear_axle_serial_nbr=rear_axle_serial_nbr,
            rear_axle_ratio=rear_axle_ratio,
            wheelbase=wheelbase,
            horsepower=horsepower,
            suspension_typ=suspension_typ,
            cab_config=cab_config,
            fifth_wheel=fifth_wheel,
            engine_brake=engine_brake,
            sleeper=sleeper,
            fuel_tank=fuel_tank,
            ac_comp_serial_nbr=ac_comp_serial_nbr,
            reefer=reefer,
            pto=pto,
            apu=apu,
            other=other,
            other_des=other_des,
            hrs_reefer=hrs_reefer,
            hrs_standby=hrs_standby,
            hrs_pto=hrs_pto,
            hrs_apu=hrs_apu,
            hrs_other=hrs_other,
            date_dep_start=date_dep_start,
            date_dep_end=date_dep_end,
            amt_salvage=amt_salvage,
            pct_note=pct_note,
            date_note_start=date_note_start,
            date_note_end=date_note_end,
            amt_fuel_tax_rep=amt_fuel_tax_rep,
            amt_prop_tax_fee=amt_prop_tax_fee,
            pct_ins_markup=pct_ins_markup,
            emp_id=emp_id,
            date_create=date_create,
            date_update=date_update,
            not_id=not_id,
            unt_misc_1=unt_misc_1,
            unt_misc_2=unt_misc_2,
            unt_misc_3=unt_misc_3,
            unt_misc_4=unt_misc_4,
            unt_misc_5=unt_misc_5,
            unt_misc_6=unt_misc_6,
            unt_misc_7=unt_misc_7,
            unt_misc_8=unt_misc_8,
            unt_misc_9=unt_misc_9,
            unt_misc_10=unt_misc_10,
            unt_misc_11=unt_misc_11,
            unt_misc_12=unt_misc_12,
            unt_misc_13=unt_misc_13,
            unt_misc_14=unt_misc_14,
            unt_misc_15=unt_misc_15,
            unt_misc_16=unt_misc_16,
            unt_misc_17=unt_misc_17,
            unt_misc_18=unt_misc_18,
            unt_misc_19=unt_misc_19,
            unt_misc_20=unt_misc_20,
            unt_misc_21=unt_misc_21,
            unt_misc_22=unt_misc_22,
            unt_misc_23=unt_misc_23,
            unt_misc_24=unt_misc_24,
            unt_misc_25=unt_misc_25,
            unt_misc_26=unt_misc_26,
            unt_misc_27=unt_misc_27,
            unt_misc_28=unt_misc_28,
            unt_misc_29=unt_misc_29,
            unt_misc_30=unt_misc_30,
            unt_misc_31=unt_misc_31,
            unt_misc_32=unt_misc_32,
            unt_misc_33=unt_misc_33,
            unt_misc_34=unt_misc_34,
            unt_misc_35=unt_misc_35,
            unt_misc_36=unt_misc_36,
            unt_misc_37=unt_misc_37,
            unt_misc_38=unt_misc_38,
            unt_misc_39=unt_misc_39,
            unt_misc_40=unt_misc_40,
            ts=ts,
            vh_typ_des=vh_typ_des,
            features=features,
            availability=availability,
            marketability_changed=marketability_changed,
            loc_id_changed=loc_id_changed,
            typ_id_changed=typ_id_changed,
            has_depreciations=has_depreciations,
            has_note_payments=has_note_payments,
        )

        return psapiamvhvindash
