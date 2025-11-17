from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="VHSLS")


@_attrs_define
class VHSLS:
    id: None | str | Unset = UNSET
    sls_typ_id: None | str | Unset = UNSET
    status: int | Unset = UNSET
    typ: int | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    cus_name: None | str | Unset = UNSET
    cus_name_cosign: None | str | Unset = UNSET
    cus_addr_1: None | str | Unset = UNSET
    cus_addr_2: None | str | Unset = UNSET
    cus_city: None | str | Unset = UNSET
    cus_county: None | str | Unset = UNSET
    cus_state: None | str | Unset = UNSET
    cus_post: None | str | Unset = UNSET
    cus_driver_license: None | str | Unset = UNSET
    cus_driver_license_cosign: None | str | Unset = UNSET
    cus_non_resident_military: int | Unset = UNSET
    cus_email: None | str | Unset = UNSET
    tax_id: None | str | Unset = UNSET
    pct_tax_rate: float | Unset = UNSET
    primary_use: int | Unset = UNSET
    len_id: None | str | Unset = UNSET
    len_name: None | str | Unset = UNSET
    vehicle_unt_id: None | str | Unset = UNSET
    vehicle_vin: None | str | Unset = UNSET
    vehicle_make: None | str | Unset = UNSET
    vehicle_model: None | str | Unset = UNSET
    vehicle_model_year: None | str | Unset = UNSET
    vehicle_cylinders: int | Unset = UNSET
    vehicle_odom: int | Unset = UNSET
    vehicle_gvwr: int | Unset = UNSET
    vehicle_condition: int | Unset = UNSET
    vehicle_typ_id: None | str | Unset = UNSET
    vehicle_marketability: int | Unset = UNSET
    trade_1_unt_id: None | str | Unset = UNSET
    trade_1_vin: None | str | Unset = UNSET
    trade_1_make: None | str | Unset = UNSET
    trade_1_model: None | str | Unset = UNSET
    trade_1_model_year: None | str | Unset = UNSET
    trade_1_odom: int | Unset = UNSET
    trade_2_unt_id: None | str | Unset = UNSET
    trade_2_vin: None | str | Unset = UNSET
    trade_2_make: None | str | Unset = UNSET
    trade_2_model: None | str | Unset = UNSET
    trade_2_model_year: None | str | Unset = UNSET
    trade_2_odom: int | Unset = UNSET
    date_pickup_1: datetime.datetime | Unset = UNSET
    amt_pickup_1: float | Unset = UNSET
    date_pickup_2: datetime.datetime | Unset = UNSET
    amt_pickup_2: float | Unset = UNSET
    date_pickup_3: datetime.datetime | Unset = UNSET
    amt_pickup_3: float | Unset = UNSET
    days_to_payment: int | Unset = UNSET
    date_payment: datetime.datetime | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    date_expire: datetime.datetime | Unset = UNSET
    date_deliver: datetime.datetime | Unset = UNSET
    date_invoice: datetime.datetime | Unset = UNSET
    emp_id_spn_1: None | str | Unset = UNSET
    emp_id_spn_2: None | str | Unset = UNSET
    emp_id_mgr_spn_1: None | str | Unset = UNSET
    emp_id_mgr_spn_2: None | str | Unset = UNSET
    emp_id_fin: None | str | Unset = UNSET
    emp_id_mgr: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    amt_our_cost: float | Unset = UNSET
    amt_gross_cost: float | Unset = UNSET
    amt_front_gross_profit: float | Unset = UNSET
    amt_back_gross_profit: float | Unset = UNSET
    amt_gross_profit: float | Unset = UNSET
    je_id: int | Unset = UNSET
    posted: int | Unset = UNSET
    unwind: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    sls_misc_1: None | str | Unset = UNSET
    sls_misc_2: None | str | Unset = UNSET
    sls_misc_3: None | str | Unset = UNSET
    sls_misc_4: None | str | Unset = UNSET
    sls_misc_5: None | str | Unset = UNSET
    sls_misc_6: None | str | Unset = UNSET
    sls_misc_7: None | str | Unset = UNSET
    sls_misc_8: None | str | Unset = UNSET
    sls_misc_9: None | str | Unset = UNSET
    sls_misc_10: None | str | Unset = UNSET
    sls_misc_11: None | str | Unset = UNSET
    sls_misc_12: None | str | Unset = UNSET
    sls_misc_13: None | str | Unset = UNSET
    sls_misc_14: None | str | Unset = UNSET
    sls_misc_15: None | str | Unset = UNSET
    sls_misc_16: None | str | Unset = UNSET
    sls_misc_17: None | str | Unset = UNSET
    sls_misc_18: None | str | Unset = UNSET
    sls_misc_19: None | str | Unset = UNSET
    sls_misc_20: None | str | Unset = UNSET
    sls_misc_21: None | str | Unset = UNSET
    sls_misc_22: None | str | Unset = UNSET
    sls_misc_23: None | str | Unset = UNSET
    sls_misc_24: None | str | Unset = UNSET
    sls_misc_25: None | str | Unset = UNSET
    sls_misc_26: None | str | Unset = UNSET
    sls_misc_27: None | str | Unset = UNSET
    sls_misc_28: None | str | Unset = UNSET
    sls_misc_29: None | str | Unset = UNSET
    sls_misc_30: None | str | Unset = UNSET
    sls_misc_31: None | str | Unset = UNSET
    sls_misc_32: None | str | Unset = UNSET
    sls_misc_33: None | str | Unset = UNSET
    sls_misc_34: None | str | Unset = UNSET
    sls_misc_35: None | str | Unset = UNSET
    sls_misc_36: None | str | Unset = UNSET
    sls_misc_37: None | str | Unset = UNSET
    sls_misc_38: None | str | Unset = UNSET
    sls_misc_39: None | str | Unset = UNSET
    sls_misc_40: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        sls_typ_id: None | str | Unset
        if isinstance(self.sls_typ_id, Unset):
            sls_typ_id = UNSET
        else:
            sls_typ_id = self.sls_typ_id

        status = self.status

        typ = self.typ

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

        cus_name_cosign: None | str | Unset
        if isinstance(self.cus_name_cosign, Unset):
            cus_name_cosign = UNSET
        else:
            cus_name_cosign = self.cus_name_cosign

        cus_addr_1: None | str | Unset
        if isinstance(self.cus_addr_1, Unset):
            cus_addr_1 = UNSET
        else:
            cus_addr_1 = self.cus_addr_1

        cus_addr_2: None | str | Unset
        if isinstance(self.cus_addr_2, Unset):
            cus_addr_2 = UNSET
        else:
            cus_addr_2 = self.cus_addr_2

        cus_city: None | str | Unset
        if isinstance(self.cus_city, Unset):
            cus_city = UNSET
        else:
            cus_city = self.cus_city

        cus_county: None | str | Unset
        if isinstance(self.cus_county, Unset):
            cus_county = UNSET
        else:
            cus_county = self.cus_county

        cus_state: None | str | Unset
        if isinstance(self.cus_state, Unset):
            cus_state = UNSET
        else:
            cus_state = self.cus_state

        cus_post: None | str | Unset
        if isinstance(self.cus_post, Unset):
            cus_post = UNSET
        else:
            cus_post = self.cus_post

        cus_driver_license: None | str | Unset
        if isinstance(self.cus_driver_license, Unset):
            cus_driver_license = UNSET
        else:
            cus_driver_license = self.cus_driver_license

        cus_driver_license_cosign: None | str | Unset
        if isinstance(self.cus_driver_license_cosign, Unset):
            cus_driver_license_cosign = UNSET
        else:
            cus_driver_license_cosign = self.cus_driver_license_cosign

        cus_non_resident_military = self.cus_non_resident_military

        cus_email: None | str | Unset
        if isinstance(self.cus_email, Unset):
            cus_email = UNSET
        else:
            cus_email = self.cus_email

        tax_id: None | str | Unset
        if isinstance(self.tax_id, Unset):
            tax_id = UNSET
        else:
            tax_id = self.tax_id

        pct_tax_rate = self.pct_tax_rate

        primary_use = self.primary_use

        len_id: None | str | Unset
        if isinstance(self.len_id, Unset):
            len_id = UNSET
        else:
            len_id = self.len_id

        len_name: None | str | Unset
        if isinstance(self.len_name, Unset):
            len_name = UNSET
        else:
            len_name = self.len_name

        vehicle_unt_id: None | str | Unset
        if isinstance(self.vehicle_unt_id, Unset):
            vehicle_unt_id = UNSET
        else:
            vehicle_unt_id = self.vehicle_unt_id

        vehicle_vin: None | str | Unset
        if isinstance(self.vehicle_vin, Unset):
            vehicle_vin = UNSET
        else:
            vehicle_vin = self.vehicle_vin

        vehicle_make: None | str | Unset
        if isinstance(self.vehicle_make, Unset):
            vehicle_make = UNSET
        else:
            vehicle_make = self.vehicle_make

        vehicle_model: None | str | Unset
        if isinstance(self.vehicle_model, Unset):
            vehicle_model = UNSET
        else:
            vehicle_model = self.vehicle_model

        vehicle_model_year: None | str | Unset
        if isinstance(self.vehicle_model_year, Unset):
            vehicle_model_year = UNSET
        else:
            vehicle_model_year = self.vehicle_model_year

        vehicle_cylinders = self.vehicle_cylinders

        vehicle_odom = self.vehicle_odom

        vehicle_gvwr = self.vehicle_gvwr

        vehicle_condition = self.vehicle_condition

        vehicle_typ_id: None | str | Unset
        if isinstance(self.vehicle_typ_id, Unset):
            vehicle_typ_id = UNSET
        else:
            vehicle_typ_id = self.vehicle_typ_id

        vehicle_marketability = self.vehicle_marketability

        trade_1_unt_id: None | str | Unset
        if isinstance(self.trade_1_unt_id, Unset):
            trade_1_unt_id = UNSET
        else:
            trade_1_unt_id = self.trade_1_unt_id

        trade_1_vin: None | str | Unset
        if isinstance(self.trade_1_vin, Unset):
            trade_1_vin = UNSET
        else:
            trade_1_vin = self.trade_1_vin

        trade_1_make: None | str | Unset
        if isinstance(self.trade_1_make, Unset):
            trade_1_make = UNSET
        else:
            trade_1_make = self.trade_1_make

        trade_1_model: None | str | Unset
        if isinstance(self.trade_1_model, Unset):
            trade_1_model = UNSET
        else:
            trade_1_model = self.trade_1_model

        trade_1_model_year: None | str | Unset
        if isinstance(self.trade_1_model_year, Unset):
            trade_1_model_year = UNSET
        else:
            trade_1_model_year = self.trade_1_model_year

        trade_1_odom = self.trade_1_odom

        trade_2_unt_id: None | str | Unset
        if isinstance(self.trade_2_unt_id, Unset):
            trade_2_unt_id = UNSET
        else:
            trade_2_unt_id = self.trade_2_unt_id

        trade_2_vin: None | str | Unset
        if isinstance(self.trade_2_vin, Unset):
            trade_2_vin = UNSET
        else:
            trade_2_vin = self.trade_2_vin

        trade_2_make: None | str | Unset
        if isinstance(self.trade_2_make, Unset):
            trade_2_make = UNSET
        else:
            trade_2_make = self.trade_2_make

        trade_2_model: None | str | Unset
        if isinstance(self.trade_2_model, Unset):
            trade_2_model = UNSET
        else:
            trade_2_model = self.trade_2_model

        trade_2_model_year: None | str | Unset
        if isinstance(self.trade_2_model_year, Unset):
            trade_2_model_year = UNSET
        else:
            trade_2_model_year = self.trade_2_model_year

        trade_2_odom = self.trade_2_odom

        date_pickup_1: str | Unset = UNSET
        if not isinstance(self.date_pickup_1, Unset):
            date_pickup_1 = self.date_pickup_1.isoformat()

        amt_pickup_1 = self.amt_pickup_1

        date_pickup_2: str | Unset = UNSET
        if not isinstance(self.date_pickup_2, Unset):
            date_pickup_2 = self.date_pickup_2.isoformat()

        amt_pickup_2 = self.amt_pickup_2

        date_pickup_3: str | Unset = UNSET
        if not isinstance(self.date_pickup_3, Unset):
            date_pickup_3 = self.date_pickup_3.isoformat()

        amt_pickup_3 = self.amt_pickup_3

        days_to_payment = self.days_to_payment

        date_payment: str | Unset = UNSET
        if not isinstance(self.date_payment, Unset):
            date_payment = self.date_payment.isoformat()

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        date_expire: str | Unset = UNSET
        if not isinstance(self.date_expire, Unset):
            date_expire = self.date_expire.isoformat()

        date_deliver: str | Unset = UNSET
        if not isinstance(self.date_deliver, Unset):
            date_deliver = self.date_deliver.isoformat()

        date_invoice: str | Unset = UNSET
        if not isinstance(self.date_invoice, Unset):
            date_invoice = self.date_invoice.isoformat()

        emp_id_spn_1: None | str | Unset
        if isinstance(self.emp_id_spn_1, Unset):
            emp_id_spn_1 = UNSET
        else:
            emp_id_spn_1 = self.emp_id_spn_1

        emp_id_spn_2: None | str | Unset
        if isinstance(self.emp_id_spn_2, Unset):
            emp_id_spn_2 = UNSET
        else:
            emp_id_spn_2 = self.emp_id_spn_2

        emp_id_mgr_spn_1: None | str | Unset
        if isinstance(self.emp_id_mgr_spn_1, Unset):
            emp_id_mgr_spn_1 = UNSET
        else:
            emp_id_mgr_spn_1 = self.emp_id_mgr_spn_1

        emp_id_mgr_spn_2: None | str | Unset
        if isinstance(self.emp_id_mgr_spn_2, Unset):
            emp_id_mgr_spn_2 = UNSET
        else:
            emp_id_mgr_spn_2 = self.emp_id_mgr_spn_2

        emp_id_fin: None | str | Unset
        if isinstance(self.emp_id_fin, Unset):
            emp_id_fin = UNSET
        else:
            emp_id_fin = self.emp_id_fin

        emp_id_mgr: None | str | Unset
        if isinstance(self.emp_id_mgr, Unset):
            emp_id_mgr = UNSET
        else:
            emp_id_mgr = self.emp_id_mgr

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        amt_our_cost = self.amt_our_cost

        amt_gross_cost = self.amt_gross_cost

        amt_front_gross_profit = self.amt_front_gross_profit

        amt_back_gross_profit = self.amt_back_gross_profit

        amt_gross_profit = self.amt_gross_profit

        je_id = self.je_id

        posted = self.posted

        unwind = self.unwind

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        sls_misc_1: None | str | Unset
        if isinstance(self.sls_misc_1, Unset):
            sls_misc_1 = UNSET
        else:
            sls_misc_1 = self.sls_misc_1

        sls_misc_2: None | str | Unset
        if isinstance(self.sls_misc_2, Unset):
            sls_misc_2 = UNSET
        else:
            sls_misc_2 = self.sls_misc_2

        sls_misc_3: None | str | Unset
        if isinstance(self.sls_misc_3, Unset):
            sls_misc_3 = UNSET
        else:
            sls_misc_3 = self.sls_misc_3

        sls_misc_4: None | str | Unset
        if isinstance(self.sls_misc_4, Unset):
            sls_misc_4 = UNSET
        else:
            sls_misc_4 = self.sls_misc_4

        sls_misc_5: None | str | Unset
        if isinstance(self.sls_misc_5, Unset):
            sls_misc_5 = UNSET
        else:
            sls_misc_5 = self.sls_misc_5

        sls_misc_6: None | str | Unset
        if isinstance(self.sls_misc_6, Unset):
            sls_misc_6 = UNSET
        else:
            sls_misc_6 = self.sls_misc_6

        sls_misc_7: None | str | Unset
        if isinstance(self.sls_misc_7, Unset):
            sls_misc_7 = UNSET
        else:
            sls_misc_7 = self.sls_misc_7

        sls_misc_8: None | str | Unset
        if isinstance(self.sls_misc_8, Unset):
            sls_misc_8 = UNSET
        else:
            sls_misc_8 = self.sls_misc_8

        sls_misc_9: None | str | Unset
        if isinstance(self.sls_misc_9, Unset):
            sls_misc_9 = UNSET
        else:
            sls_misc_9 = self.sls_misc_9

        sls_misc_10: None | str | Unset
        if isinstance(self.sls_misc_10, Unset):
            sls_misc_10 = UNSET
        else:
            sls_misc_10 = self.sls_misc_10

        sls_misc_11: None | str | Unset
        if isinstance(self.sls_misc_11, Unset):
            sls_misc_11 = UNSET
        else:
            sls_misc_11 = self.sls_misc_11

        sls_misc_12: None | str | Unset
        if isinstance(self.sls_misc_12, Unset):
            sls_misc_12 = UNSET
        else:
            sls_misc_12 = self.sls_misc_12

        sls_misc_13: None | str | Unset
        if isinstance(self.sls_misc_13, Unset):
            sls_misc_13 = UNSET
        else:
            sls_misc_13 = self.sls_misc_13

        sls_misc_14: None | str | Unset
        if isinstance(self.sls_misc_14, Unset):
            sls_misc_14 = UNSET
        else:
            sls_misc_14 = self.sls_misc_14

        sls_misc_15: None | str | Unset
        if isinstance(self.sls_misc_15, Unset):
            sls_misc_15 = UNSET
        else:
            sls_misc_15 = self.sls_misc_15

        sls_misc_16: None | str | Unset
        if isinstance(self.sls_misc_16, Unset):
            sls_misc_16 = UNSET
        else:
            sls_misc_16 = self.sls_misc_16

        sls_misc_17: None | str | Unset
        if isinstance(self.sls_misc_17, Unset):
            sls_misc_17 = UNSET
        else:
            sls_misc_17 = self.sls_misc_17

        sls_misc_18: None | str | Unset
        if isinstance(self.sls_misc_18, Unset):
            sls_misc_18 = UNSET
        else:
            sls_misc_18 = self.sls_misc_18

        sls_misc_19: None | str | Unset
        if isinstance(self.sls_misc_19, Unset):
            sls_misc_19 = UNSET
        else:
            sls_misc_19 = self.sls_misc_19

        sls_misc_20: None | str | Unset
        if isinstance(self.sls_misc_20, Unset):
            sls_misc_20 = UNSET
        else:
            sls_misc_20 = self.sls_misc_20

        sls_misc_21: None | str | Unset
        if isinstance(self.sls_misc_21, Unset):
            sls_misc_21 = UNSET
        else:
            sls_misc_21 = self.sls_misc_21

        sls_misc_22: None | str | Unset
        if isinstance(self.sls_misc_22, Unset):
            sls_misc_22 = UNSET
        else:
            sls_misc_22 = self.sls_misc_22

        sls_misc_23: None | str | Unset
        if isinstance(self.sls_misc_23, Unset):
            sls_misc_23 = UNSET
        else:
            sls_misc_23 = self.sls_misc_23

        sls_misc_24: None | str | Unset
        if isinstance(self.sls_misc_24, Unset):
            sls_misc_24 = UNSET
        else:
            sls_misc_24 = self.sls_misc_24

        sls_misc_25: None | str | Unset
        if isinstance(self.sls_misc_25, Unset):
            sls_misc_25 = UNSET
        else:
            sls_misc_25 = self.sls_misc_25

        sls_misc_26: None | str | Unset
        if isinstance(self.sls_misc_26, Unset):
            sls_misc_26 = UNSET
        else:
            sls_misc_26 = self.sls_misc_26

        sls_misc_27: None | str | Unset
        if isinstance(self.sls_misc_27, Unset):
            sls_misc_27 = UNSET
        else:
            sls_misc_27 = self.sls_misc_27

        sls_misc_28: None | str | Unset
        if isinstance(self.sls_misc_28, Unset):
            sls_misc_28 = UNSET
        else:
            sls_misc_28 = self.sls_misc_28

        sls_misc_29: None | str | Unset
        if isinstance(self.sls_misc_29, Unset):
            sls_misc_29 = UNSET
        else:
            sls_misc_29 = self.sls_misc_29

        sls_misc_30: None | str | Unset
        if isinstance(self.sls_misc_30, Unset):
            sls_misc_30 = UNSET
        else:
            sls_misc_30 = self.sls_misc_30

        sls_misc_31: None | str | Unset
        if isinstance(self.sls_misc_31, Unset):
            sls_misc_31 = UNSET
        else:
            sls_misc_31 = self.sls_misc_31

        sls_misc_32: None | str | Unset
        if isinstance(self.sls_misc_32, Unset):
            sls_misc_32 = UNSET
        else:
            sls_misc_32 = self.sls_misc_32

        sls_misc_33: None | str | Unset
        if isinstance(self.sls_misc_33, Unset):
            sls_misc_33 = UNSET
        else:
            sls_misc_33 = self.sls_misc_33

        sls_misc_34: None | str | Unset
        if isinstance(self.sls_misc_34, Unset):
            sls_misc_34 = UNSET
        else:
            sls_misc_34 = self.sls_misc_34

        sls_misc_35: None | str | Unset
        if isinstance(self.sls_misc_35, Unset):
            sls_misc_35 = UNSET
        else:
            sls_misc_35 = self.sls_misc_35

        sls_misc_36: None | str | Unset
        if isinstance(self.sls_misc_36, Unset):
            sls_misc_36 = UNSET
        else:
            sls_misc_36 = self.sls_misc_36

        sls_misc_37: None | str | Unset
        if isinstance(self.sls_misc_37, Unset):
            sls_misc_37 = UNSET
        else:
            sls_misc_37 = self.sls_misc_37

        sls_misc_38: None | str | Unset
        if isinstance(self.sls_misc_38, Unset):
            sls_misc_38 = UNSET
        else:
            sls_misc_38 = self.sls_misc_38

        sls_misc_39: None | str | Unset
        if isinstance(self.sls_misc_39, Unset):
            sls_misc_39 = UNSET
        else:
            sls_misc_39 = self.sls_misc_39

        sls_misc_40: None | str | Unset
        if isinstance(self.sls_misc_40, Unset):
            sls_misc_40 = UNSET
        else:
            sls_misc_40 = self.sls_misc_40

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if sls_typ_id is not UNSET:
            field_dict["SlsTypId"] = sls_typ_id
        if status is not UNSET:
            field_dict["Status"] = status
        if typ is not UNSET:
            field_dict["Typ"] = typ
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if cus_name is not UNSET:
            field_dict["CusName"] = cus_name
        if cus_name_cosign is not UNSET:
            field_dict["CusNameCosign"] = cus_name_cosign
        if cus_addr_1 is not UNSET:
            field_dict["CusAddr1"] = cus_addr_1
        if cus_addr_2 is not UNSET:
            field_dict["CusAddr2"] = cus_addr_2
        if cus_city is not UNSET:
            field_dict["CusCity"] = cus_city
        if cus_county is not UNSET:
            field_dict["CusCounty"] = cus_county
        if cus_state is not UNSET:
            field_dict["CusState"] = cus_state
        if cus_post is not UNSET:
            field_dict["CusPost"] = cus_post
        if cus_driver_license is not UNSET:
            field_dict["CusDriverLicense"] = cus_driver_license
        if cus_driver_license_cosign is not UNSET:
            field_dict["CusDriverLicenseCosign"] = cus_driver_license_cosign
        if cus_non_resident_military is not UNSET:
            field_dict["CusNonResidentMilitary"] = cus_non_resident_military
        if cus_email is not UNSET:
            field_dict["CusEmail"] = cus_email
        if tax_id is not UNSET:
            field_dict["TaxId"] = tax_id
        if pct_tax_rate is not UNSET:
            field_dict["PctTaxRate"] = pct_tax_rate
        if primary_use is not UNSET:
            field_dict["PrimaryUse"] = primary_use
        if len_id is not UNSET:
            field_dict["LenId"] = len_id
        if len_name is not UNSET:
            field_dict["LenName"] = len_name
        if vehicle_unt_id is not UNSET:
            field_dict["VehicleUntId"] = vehicle_unt_id
        if vehicle_vin is not UNSET:
            field_dict["VehicleVin"] = vehicle_vin
        if vehicle_make is not UNSET:
            field_dict["VehicleMake"] = vehicle_make
        if vehicle_model is not UNSET:
            field_dict["VehicleModel"] = vehicle_model
        if vehicle_model_year is not UNSET:
            field_dict["VehicleModelYear"] = vehicle_model_year
        if vehicle_cylinders is not UNSET:
            field_dict["VehicleCylinders"] = vehicle_cylinders
        if vehicle_odom is not UNSET:
            field_dict["VehicleOdom"] = vehicle_odom
        if vehicle_gvwr is not UNSET:
            field_dict["VehicleGVWR"] = vehicle_gvwr
        if vehicle_condition is not UNSET:
            field_dict["VehicleCondition"] = vehicle_condition
        if vehicle_typ_id is not UNSET:
            field_dict["VehicleTypId"] = vehicle_typ_id
        if vehicle_marketability is not UNSET:
            field_dict["VehicleMarketability"] = vehicle_marketability
        if trade_1_unt_id is not UNSET:
            field_dict["Trade1UntId"] = trade_1_unt_id
        if trade_1_vin is not UNSET:
            field_dict["Trade1Vin"] = trade_1_vin
        if trade_1_make is not UNSET:
            field_dict["Trade1Make"] = trade_1_make
        if trade_1_model is not UNSET:
            field_dict["Trade1Model"] = trade_1_model
        if trade_1_model_year is not UNSET:
            field_dict["Trade1ModelYear"] = trade_1_model_year
        if trade_1_odom is not UNSET:
            field_dict["Trade1Odom"] = trade_1_odom
        if trade_2_unt_id is not UNSET:
            field_dict["Trade2UntId"] = trade_2_unt_id
        if trade_2_vin is not UNSET:
            field_dict["Trade2Vin"] = trade_2_vin
        if trade_2_make is not UNSET:
            field_dict["Trade2Make"] = trade_2_make
        if trade_2_model is not UNSET:
            field_dict["Trade2Model"] = trade_2_model
        if trade_2_model_year is not UNSET:
            field_dict["Trade2ModelYear"] = trade_2_model_year
        if trade_2_odom is not UNSET:
            field_dict["Trade2Odom"] = trade_2_odom
        if date_pickup_1 is not UNSET:
            field_dict["DatePickup1"] = date_pickup_1
        if amt_pickup_1 is not UNSET:
            field_dict["AmtPickup1"] = amt_pickup_1
        if date_pickup_2 is not UNSET:
            field_dict["DatePickup2"] = date_pickup_2
        if amt_pickup_2 is not UNSET:
            field_dict["AmtPickup2"] = amt_pickup_2
        if date_pickup_3 is not UNSET:
            field_dict["DatePickup3"] = date_pickup_3
        if amt_pickup_3 is not UNSET:
            field_dict["AmtPickup3"] = amt_pickup_3
        if days_to_payment is not UNSET:
            field_dict["DaysToPayment"] = days_to_payment
        if date_payment is not UNSET:
            field_dict["DatePayment"] = date_payment
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if date_expire is not UNSET:
            field_dict["DateExpire"] = date_expire
        if date_deliver is not UNSET:
            field_dict["DateDeliver"] = date_deliver
        if date_invoice is not UNSET:
            field_dict["DateInvoice"] = date_invoice
        if emp_id_spn_1 is not UNSET:
            field_dict["EmpIdSpn1"] = emp_id_spn_1
        if emp_id_spn_2 is not UNSET:
            field_dict["EmpIdSpn2"] = emp_id_spn_2
        if emp_id_mgr_spn_1 is not UNSET:
            field_dict["EmpIdMgrSpn1"] = emp_id_mgr_spn_1
        if emp_id_mgr_spn_2 is not UNSET:
            field_dict["EmpIdMgrSpn2"] = emp_id_mgr_spn_2
        if emp_id_fin is not UNSET:
            field_dict["EmpIdFin"] = emp_id_fin
        if emp_id_mgr is not UNSET:
            field_dict["EmpIdMgr"] = emp_id_mgr
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if amt_our_cost is not UNSET:
            field_dict["AmtOurCost"] = amt_our_cost
        if amt_gross_cost is not UNSET:
            field_dict["AmtGrossCost"] = amt_gross_cost
        if amt_front_gross_profit is not UNSET:
            field_dict["AmtFrontGrossProfit"] = amt_front_gross_profit
        if amt_back_gross_profit is not UNSET:
            field_dict["AmtBackGrossProfit"] = amt_back_gross_profit
        if amt_gross_profit is not UNSET:
            field_dict["AmtGrossProfit"] = amt_gross_profit
        if je_id is not UNSET:
            field_dict["JeId"] = je_id
        if posted is not UNSET:
            field_dict["Posted"] = posted
        if unwind is not UNSET:
            field_dict["Unwind"] = unwind
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if sls_misc_1 is not UNSET:
            field_dict["SlsMisc1"] = sls_misc_1
        if sls_misc_2 is not UNSET:
            field_dict["SlsMisc2"] = sls_misc_2
        if sls_misc_3 is not UNSET:
            field_dict["SlsMisc3"] = sls_misc_3
        if sls_misc_4 is not UNSET:
            field_dict["SlsMisc4"] = sls_misc_4
        if sls_misc_5 is not UNSET:
            field_dict["SlsMisc5"] = sls_misc_5
        if sls_misc_6 is not UNSET:
            field_dict["SlsMisc6"] = sls_misc_6
        if sls_misc_7 is not UNSET:
            field_dict["SlsMisc7"] = sls_misc_7
        if sls_misc_8 is not UNSET:
            field_dict["SlsMisc8"] = sls_misc_8
        if sls_misc_9 is not UNSET:
            field_dict["SlsMisc9"] = sls_misc_9
        if sls_misc_10 is not UNSET:
            field_dict["SlsMisc10"] = sls_misc_10
        if sls_misc_11 is not UNSET:
            field_dict["SlsMisc11"] = sls_misc_11
        if sls_misc_12 is not UNSET:
            field_dict["SlsMisc12"] = sls_misc_12
        if sls_misc_13 is not UNSET:
            field_dict["SlsMisc13"] = sls_misc_13
        if sls_misc_14 is not UNSET:
            field_dict["SlsMisc14"] = sls_misc_14
        if sls_misc_15 is not UNSET:
            field_dict["SlsMisc15"] = sls_misc_15
        if sls_misc_16 is not UNSET:
            field_dict["SlsMisc16"] = sls_misc_16
        if sls_misc_17 is not UNSET:
            field_dict["SlsMisc17"] = sls_misc_17
        if sls_misc_18 is not UNSET:
            field_dict["SlsMisc18"] = sls_misc_18
        if sls_misc_19 is not UNSET:
            field_dict["SlsMisc19"] = sls_misc_19
        if sls_misc_20 is not UNSET:
            field_dict["SlsMisc20"] = sls_misc_20
        if sls_misc_21 is not UNSET:
            field_dict["SlsMisc21"] = sls_misc_21
        if sls_misc_22 is not UNSET:
            field_dict["SlsMisc22"] = sls_misc_22
        if sls_misc_23 is not UNSET:
            field_dict["SlsMisc23"] = sls_misc_23
        if sls_misc_24 is not UNSET:
            field_dict["SlsMisc24"] = sls_misc_24
        if sls_misc_25 is not UNSET:
            field_dict["SlsMisc25"] = sls_misc_25
        if sls_misc_26 is not UNSET:
            field_dict["SlsMisc26"] = sls_misc_26
        if sls_misc_27 is not UNSET:
            field_dict["SlsMisc27"] = sls_misc_27
        if sls_misc_28 is not UNSET:
            field_dict["SlsMisc28"] = sls_misc_28
        if sls_misc_29 is not UNSET:
            field_dict["SlsMisc29"] = sls_misc_29
        if sls_misc_30 is not UNSET:
            field_dict["SlsMisc30"] = sls_misc_30
        if sls_misc_31 is not UNSET:
            field_dict["SlsMisc31"] = sls_misc_31
        if sls_misc_32 is not UNSET:
            field_dict["SlsMisc32"] = sls_misc_32
        if sls_misc_33 is not UNSET:
            field_dict["SlsMisc33"] = sls_misc_33
        if sls_misc_34 is not UNSET:
            field_dict["SlsMisc34"] = sls_misc_34
        if sls_misc_35 is not UNSET:
            field_dict["SlsMisc35"] = sls_misc_35
        if sls_misc_36 is not UNSET:
            field_dict["SlsMisc36"] = sls_misc_36
        if sls_misc_37 is not UNSET:
            field_dict["SlsMisc37"] = sls_misc_37
        if sls_misc_38 is not UNSET:
            field_dict["SlsMisc38"] = sls_misc_38
        if sls_misc_39 is not UNSET:
            field_dict["SlsMisc39"] = sls_misc_39
        if sls_misc_40 is not UNSET:
            field_dict["SlsMisc40"] = sls_misc_40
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

        def _parse_sls_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_typ_id = _parse_sls_typ_id(d.pop("SlsTypId", UNSET))

        status = d.pop("Status", UNSET)

        typ = d.pop("Typ", UNSET)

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

        def _parse_cus_name_cosign(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_name_cosign = _parse_cus_name_cosign(d.pop("CusNameCosign", UNSET))

        def _parse_cus_addr_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_addr_1 = _parse_cus_addr_1(d.pop("CusAddr1", UNSET))

        def _parse_cus_addr_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_addr_2 = _parse_cus_addr_2(d.pop("CusAddr2", UNSET))

        def _parse_cus_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_city = _parse_cus_city(d.pop("CusCity", UNSET))

        def _parse_cus_county(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_county = _parse_cus_county(d.pop("CusCounty", UNSET))

        def _parse_cus_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_state = _parse_cus_state(d.pop("CusState", UNSET))

        def _parse_cus_post(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_post = _parse_cus_post(d.pop("CusPost", UNSET))

        def _parse_cus_driver_license(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_driver_license = _parse_cus_driver_license(d.pop("CusDriverLicense", UNSET))

        def _parse_cus_driver_license_cosign(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_driver_license_cosign = _parse_cus_driver_license_cosign(d.pop("CusDriverLicenseCosign", UNSET))

        cus_non_resident_military = d.pop("CusNonResidentMilitary", UNSET)

        def _parse_cus_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_email = _parse_cus_email(d.pop("CusEmail", UNSET))

        def _parse_tax_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_id = _parse_tax_id(d.pop("TaxId", UNSET))

        pct_tax_rate = d.pop("PctTaxRate", UNSET)

        primary_use = d.pop("PrimaryUse", UNSET)

        def _parse_len_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        len_id = _parse_len_id(d.pop("LenId", UNSET))

        def _parse_len_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        len_name = _parse_len_name(d.pop("LenName", UNSET))

        def _parse_vehicle_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vehicle_unt_id = _parse_vehicle_unt_id(d.pop("VehicleUntId", UNSET))

        def _parse_vehicle_vin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vehicle_vin = _parse_vehicle_vin(d.pop("VehicleVin", UNSET))

        def _parse_vehicle_make(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vehicle_make = _parse_vehicle_make(d.pop("VehicleMake", UNSET))

        def _parse_vehicle_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vehicle_model = _parse_vehicle_model(d.pop("VehicleModel", UNSET))

        def _parse_vehicle_model_year(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vehicle_model_year = _parse_vehicle_model_year(d.pop("VehicleModelYear", UNSET))

        vehicle_cylinders = d.pop("VehicleCylinders", UNSET)

        vehicle_odom = d.pop("VehicleOdom", UNSET)

        vehicle_gvwr = d.pop("VehicleGVWR", UNSET)

        vehicle_condition = d.pop("VehicleCondition", UNSET)

        def _parse_vehicle_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vehicle_typ_id = _parse_vehicle_typ_id(d.pop("VehicleTypId", UNSET))

        vehicle_marketability = d.pop("VehicleMarketability", UNSET)

        def _parse_trade_1_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_1_unt_id = _parse_trade_1_unt_id(d.pop("Trade1UntId", UNSET))

        def _parse_trade_1_vin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_1_vin = _parse_trade_1_vin(d.pop("Trade1Vin", UNSET))

        def _parse_trade_1_make(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_1_make = _parse_trade_1_make(d.pop("Trade1Make", UNSET))

        def _parse_trade_1_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_1_model = _parse_trade_1_model(d.pop("Trade1Model", UNSET))

        def _parse_trade_1_model_year(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_1_model_year = _parse_trade_1_model_year(d.pop("Trade1ModelYear", UNSET))

        trade_1_odom = d.pop("Trade1Odom", UNSET)

        def _parse_trade_2_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_2_unt_id = _parse_trade_2_unt_id(d.pop("Trade2UntId", UNSET))

        def _parse_trade_2_vin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_2_vin = _parse_trade_2_vin(d.pop("Trade2Vin", UNSET))

        def _parse_trade_2_make(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_2_make = _parse_trade_2_make(d.pop("Trade2Make", UNSET))

        def _parse_trade_2_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_2_model = _parse_trade_2_model(d.pop("Trade2Model", UNSET))

        def _parse_trade_2_model_year(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_2_model_year = _parse_trade_2_model_year(d.pop("Trade2ModelYear", UNSET))

        trade_2_odom = d.pop("Trade2Odom", UNSET)

        _date_pickup_1 = d.pop("DatePickup1", UNSET)
        date_pickup_1: datetime.datetime | Unset
        if isinstance(_date_pickup_1, Unset):
            date_pickup_1 = UNSET
        else:
            date_pickup_1 = isoparse(_date_pickup_1)

        amt_pickup_1 = d.pop("AmtPickup1", UNSET)

        _date_pickup_2 = d.pop("DatePickup2", UNSET)
        date_pickup_2: datetime.datetime | Unset
        if isinstance(_date_pickup_2, Unset):
            date_pickup_2 = UNSET
        else:
            date_pickup_2 = isoparse(_date_pickup_2)

        amt_pickup_2 = d.pop("AmtPickup2", UNSET)

        _date_pickup_3 = d.pop("DatePickup3", UNSET)
        date_pickup_3: datetime.datetime | Unset
        if isinstance(_date_pickup_3, Unset):
            date_pickup_3 = UNSET
        else:
            date_pickup_3 = isoparse(_date_pickup_3)

        amt_pickup_3 = d.pop("AmtPickup3", UNSET)

        days_to_payment = d.pop("DaysToPayment", UNSET)

        _date_payment = d.pop("DatePayment", UNSET)
        date_payment: datetime.datetime | Unset
        if isinstance(_date_payment, Unset):
            date_payment = UNSET
        else:
            date_payment = isoparse(_date_payment)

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

        _date_expire = d.pop("DateExpire", UNSET)
        date_expire: datetime.datetime | Unset
        if isinstance(_date_expire, Unset):
            date_expire = UNSET
        else:
            date_expire = isoparse(_date_expire)

        _date_deliver = d.pop("DateDeliver", UNSET)
        date_deliver: datetime.datetime | Unset
        if isinstance(_date_deliver, Unset):
            date_deliver = UNSET
        else:
            date_deliver = isoparse(_date_deliver)

        _date_invoice = d.pop("DateInvoice", UNSET)
        date_invoice: datetime.datetime | Unset
        if isinstance(_date_invoice, Unset):
            date_invoice = UNSET
        else:
            date_invoice = isoparse(_date_invoice)

        def _parse_emp_id_spn_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_spn_1 = _parse_emp_id_spn_1(d.pop("EmpIdSpn1", UNSET))

        def _parse_emp_id_spn_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_spn_2 = _parse_emp_id_spn_2(d.pop("EmpIdSpn2", UNSET))

        def _parse_emp_id_mgr_spn_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_mgr_spn_1 = _parse_emp_id_mgr_spn_1(d.pop("EmpIdMgrSpn1", UNSET))

        def _parse_emp_id_mgr_spn_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_mgr_spn_2 = _parse_emp_id_mgr_spn_2(d.pop("EmpIdMgrSpn2", UNSET))

        def _parse_emp_id_fin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_fin = _parse_emp_id_fin(d.pop("EmpIdFin", UNSET))

        def _parse_emp_id_mgr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_mgr = _parse_emp_id_mgr(d.pop("EmpIdMgr", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        amt_our_cost = d.pop("AmtOurCost", UNSET)

        amt_gross_cost = d.pop("AmtGrossCost", UNSET)

        amt_front_gross_profit = d.pop("AmtFrontGrossProfit", UNSET)

        amt_back_gross_profit = d.pop("AmtBackGrossProfit", UNSET)

        amt_gross_profit = d.pop("AmtGrossProfit", UNSET)

        je_id = d.pop("JeId", UNSET)

        posted = d.pop("Posted", UNSET)

        unwind = d.pop("Unwind", UNSET)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_sls_misc_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_1 = _parse_sls_misc_1(d.pop("SlsMisc1", UNSET))

        def _parse_sls_misc_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_2 = _parse_sls_misc_2(d.pop("SlsMisc2", UNSET))

        def _parse_sls_misc_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_3 = _parse_sls_misc_3(d.pop("SlsMisc3", UNSET))

        def _parse_sls_misc_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_4 = _parse_sls_misc_4(d.pop("SlsMisc4", UNSET))

        def _parse_sls_misc_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_5 = _parse_sls_misc_5(d.pop("SlsMisc5", UNSET))

        def _parse_sls_misc_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_6 = _parse_sls_misc_6(d.pop("SlsMisc6", UNSET))

        def _parse_sls_misc_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_7 = _parse_sls_misc_7(d.pop("SlsMisc7", UNSET))

        def _parse_sls_misc_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_8 = _parse_sls_misc_8(d.pop("SlsMisc8", UNSET))

        def _parse_sls_misc_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_9 = _parse_sls_misc_9(d.pop("SlsMisc9", UNSET))

        def _parse_sls_misc_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_10 = _parse_sls_misc_10(d.pop("SlsMisc10", UNSET))

        def _parse_sls_misc_11(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_11 = _parse_sls_misc_11(d.pop("SlsMisc11", UNSET))

        def _parse_sls_misc_12(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_12 = _parse_sls_misc_12(d.pop("SlsMisc12", UNSET))

        def _parse_sls_misc_13(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_13 = _parse_sls_misc_13(d.pop("SlsMisc13", UNSET))

        def _parse_sls_misc_14(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_14 = _parse_sls_misc_14(d.pop("SlsMisc14", UNSET))

        def _parse_sls_misc_15(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_15 = _parse_sls_misc_15(d.pop("SlsMisc15", UNSET))

        def _parse_sls_misc_16(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_16 = _parse_sls_misc_16(d.pop("SlsMisc16", UNSET))

        def _parse_sls_misc_17(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_17 = _parse_sls_misc_17(d.pop("SlsMisc17", UNSET))

        def _parse_sls_misc_18(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_18 = _parse_sls_misc_18(d.pop("SlsMisc18", UNSET))

        def _parse_sls_misc_19(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_19 = _parse_sls_misc_19(d.pop("SlsMisc19", UNSET))

        def _parse_sls_misc_20(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_20 = _parse_sls_misc_20(d.pop("SlsMisc20", UNSET))

        def _parse_sls_misc_21(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_21 = _parse_sls_misc_21(d.pop("SlsMisc21", UNSET))

        def _parse_sls_misc_22(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_22 = _parse_sls_misc_22(d.pop("SlsMisc22", UNSET))

        def _parse_sls_misc_23(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_23 = _parse_sls_misc_23(d.pop("SlsMisc23", UNSET))

        def _parse_sls_misc_24(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_24 = _parse_sls_misc_24(d.pop("SlsMisc24", UNSET))

        def _parse_sls_misc_25(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_25 = _parse_sls_misc_25(d.pop("SlsMisc25", UNSET))

        def _parse_sls_misc_26(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_26 = _parse_sls_misc_26(d.pop("SlsMisc26", UNSET))

        def _parse_sls_misc_27(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_27 = _parse_sls_misc_27(d.pop("SlsMisc27", UNSET))

        def _parse_sls_misc_28(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_28 = _parse_sls_misc_28(d.pop("SlsMisc28", UNSET))

        def _parse_sls_misc_29(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_29 = _parse_sls_misc_29(d.pop("SlsMisc29", UNSET))

        def _parse_sls_misc_30(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_30 = _parse_sls_misc_30(d.pop("SlsMisc30", UNSET))

        def _parse_sls_misc_31(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_31 = _parse_sls_misc_31(d.pop("SlsMisc31", UNSET))

        def _parse_sls_misc_32(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_32 = _parse_sls_misc_32(d.pop("SlsMisc32", UNSET))

        def _parse_sls_misc_33(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_33 = _parse_sls_misc_33(d.pop("SlsMisc33", UNSET))

        def _parse_sls_misc_34(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_34 = _parse_sls_misc_34(d.pop("SlsMisc34", UNSET))

        def _parse_sls_misc_35(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_35 = _parse_sls_misc_35(d.pop("SlsMisc35", UNSET))

        def _parse_sls_misc_36(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_36 = _parse_sls_misc_36(d.pop("SlsMisc36", UNSET))

        def _parse_sls_misc_37(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_37 = _parse_sls_misc_37(d.pop("SlsMisc37", UNSET))

        def _parse_sls_misc_38(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_38 = _parse_sls_misc_38(d.pop("SlsMisc38", UNSET))

        def _parse_sls_misc_39(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_39 = _parse_sls_misc_39(d.pop("SlsMisc39", UNSET))

        def _parse_sls_misc_40(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_40 = _parse_sls_misc_40(d.pop("SlsMisc40", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        vhsls = cls(
            id=id,
            sls_typ_id=sls_typ_id,
            status=status,
            typ=typ,
            cus_id=cus_id,
            cus_name=cus_name,
            cus_name_cosign=cus_name_cosign,
            cus_addr_1=cus_addr_1,
            cus_addr_2=cus_addr_2,
            cus_city=cus_city,
            cus_county=cus_county,
            cus_state=cus_state,
            cus_post=cus_post,
            cus_driver_license=cus_driver_license,
            cus_driver_license_cosign=cus_driver_license_cosign,
            cus_non_resident_military=cus_non_resident_military,
            cus_email=cus_email,
            tax_id=tax_id,
            pct_tax_rate=pct_tax_rate,
            primary_use=primary_use,
            len_id=len_id,
            len_name=len_name,
            vehicle_unt_id=vehicle_unt_id,
            vehicle_vin=vehicle_vin,
            vehicle_make=vehicle_make,
            vehicle_model=vehicle_model,
            vehicle_model_year=vehicle_model_year,
            vehicle_cylinders=vehicle_cylinders,
            vehicle_odom=vehicle_odom,
            vehicle_gvwr=vehicle_gvwr,
            vehicle_condition=vehicle_condition,
            vehicle_typ_id=vehicle_typ_id,
            vehicle_marketability=vehicle_marketability,
            trade_1_unt_id=trade_1_unt_id,
            trade_1_vin=trade_1_vin,
            trade_1_make=trade_1_make,
            trade_1_model=trade_1_model,
            trade_1_model_year=trade_1_model_year,
            trade_1_odom=trade_1_odom,
            trade_2_unt_id=trade_2_unt_id,
            trade_2_vin=trade_2_vin,
            trade_2_make=trade_2_make,
            trade_2_model=trade_2_model,
            trade_2_model_year=trade_2_model_year,
            trade_2_odom=trade_2_odom,
            date_pickup_1=date_pickup_1,
            amt_pickup_1=amt_pickup_1,
            date_pickup_2=date_pickup_2,
            amt_pickup_2=amt_pickup_2,
            date_pickup_3=date_pickup_3,
            amt_pickup_3=amt_pickup_3,
            days_to_payment=days_to_payment,
            date_payment=date_payment,
            date_create=date_create,
            date_update=date_update,
            date_expire=date_expire,
            date_deliver=date_deliver,
            date_invoice=date_invoice,
            emp_id_spn_1=emp_id_spn_1,
            emp_id_spn_2=emp_id_spn_2,
            emp_id_mgr_spn_1=emp_id_mgr_spn_1,
            emp_id_mgr_spn_2=emp_id_mgr_spn_2,
            emp_id_fin=emp_id_fin,
            emp_id_mgr=emp_id_mgr,
            emp_id=emp_id,
            amt_our_cost=amt_our_cost,
            amt_gross_cost=amt_gross_cost,
            amt_front_gross_profit=amt_front_gross_profit,
            amt_back_gross_profit=amt_back_gross_profit,
            amt_gross_profit=amt_gross_profit,
            je_id=je_id,
            posted=posted,
            unwind=unwind,
            brn_id=brn_id,
            sls_misc_1=sls_misc_1,
            sls_misc_2=sls_misc_2,
            sls_misc_3=sls_misc_3,
            sls_misc_4=sls_misc_4,
            sls_misc_5=sls_misc_5,
            sls_misc_6=sls_misc_6,
            sls_misc_7=sls_misc_7,
            sls_misc_8=sls_misc_8,
            sls_misc_9=sls_misc_9,
            sls_misc_10=sls_misc_10,
            sls_misc_11=sls_misc_11,
            sls_misc_12=sls_misc_12,
            sls_misc_13=sls_misc_13,
            sls_misc_14=sls_misc_14,
            sls_misc_15=sls_misc_15,
            sls_misc_16=sls_misc_16,
            sls_misc_17=sls_misc_17,
            sls_misc_18=sls_misc_18,
            sls_misc_19=sls_misc_19,
            sls_misc_20=sls_misc_20,
            sls_misc_21=sls_misc_21,
            sls_misc_22=sls_misc_22,
            sls_misc_23=sls_misc_23,
            sls_misc_24=sls_misc_24,
            sls_misc_25=sls_misc_25,
            sls_misc_26=sls_misc_26,
            sls_misc_27=sls_misc_27,
            sls_misc_28=sls_misc_28,
            sls_misc_29=sls_misc_29,
            sls_misc_30=sls_misc_30,
            sls_misc_31=sls_misc_31,
            sls_misc_32=sls_misc_32,
            sls_misc_33=sls_misc_33,
            sls_misc_34=sls_misc_34,
            sls_misc_35=sls_misc_35,
            sls_misc_36=sls_misc_36,
            sls_misc_37=sls_misc_37,
            sls_misc_38=sls_misc_38,
            sls_misc_39=sls_misc_39,
            sls_misc_40=sls_misc_40,
            ts=ts,
        )

        return vhsls
