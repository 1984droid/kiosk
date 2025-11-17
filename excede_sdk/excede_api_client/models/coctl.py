from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="COCTL")


@_attrs_define
class COCTL:
    id: None | str | Unset = UNSET
    serial_nbr: None | str | Unset = UNSET
    generation_delimiter: None | str | Unset = UNSET
    emp_id_auto: int | Unset = UNSET
    emp_id_last: int | Unset = UNSET
    emp_misc_des_1: None | str | Unset = UNSET
    emp_misc_des_2: None | str | Unset = UNSET
    emp_misc_des_3: None | str | Unset = UNSET
    emp_misc_des_4: None | str | Unset = UNSET
    emp_misc_des_5: None | str | Unset = UNSET
    cus_id_auto: int | Unset = UNSET
    cus_id_last: int | Unset = UNSET
    cus_misc_des_1: None | str | Unset = UNSET
    cus_misc_des_2: None | str | Unset = UNSET
    cus_misc_des_3: None | str | Unset = UNSET
    cus_misc_des_4: None | str | Unset = UNSET
    cus_misc_des_5: None | str | Unset = UNSET
    cus_misc_des_6: None | str | Unset = UNSET
    cus_misc_des_7: None | str | Unset = UNSET
    cus_misc_des_8: None | str | Unset = UNSET
    cus_misc_des_9: None | str | Unset = UNSET
    cus_misc_des_10: None | str | Unset = UNSET
    cus_misc_des_11: None | str | Unset = UNSET
    cus_misc_des_12: None | str | Unset = UNSET
    cus_misc_des_13: None | str | Unset = UNSET
    cus_misc_des_14: None | str | Unset = UNSET
    cus_misc_des_15: None | str | Unset = UNSET
    cus_misc_des_16: None | str | Unset = UNSET
    cus_misc_des_17: None | str | Unset = UNSET
    cus_misc_des_18: None | str | Unset = UNSET
    cus_misc_des_19: None | str | Unset = UNSET
    cus_misc_des_20: None | str | Unset = UNSET
    ven_id_auto: int | Unset = UNSET
    ven_id_last: int | Unset = UNSET
    ven_misc_des_1: None | str | Unset = UNSET
    ven_misc_des_2: None | str | Unset = UNSET
    ven_misc_des_3: None | str | Unset = UNSET
    ven_misc_des_4: None | str | Unset = UNSET
    ven_misc_des_5: None | str | Unset = UNSET
    prt_misc_des_1: None | str | Unset = UNSET
    prt_misc_des_2: None | str | Unset = UNSET
    prt_misc_des_3: None | str | Unset = UNSET
    prt_misc_des_4: None | str | Unset = UNSET
    prt_misc_des_5: None | str | Unset = UNSET
    prt_misc_des_6: None | str | Unset = UNSET
    prt_misc_des_7: None | str | Unset = UNSET
    prt_misc_des_8: None | str | Unset = UNSET
    prt_misc_des_9: None | str | Unset = UNSET
    prt_misc_des_10: None | str | Unset = UNSET
    prt_misc_des_11: None | str | Unset = UNSET
    prt_misc_des_12: None | str | Unset = UNSET
    prt_misc_des_13: None | str | Unset = UNSET
    prt_misc_des_14: None | str | Unset = UNSET
    prt_misc_des_15: None | str | Unset = UNSET
    prt_misc_des_16: None | str | Unset = UNSET
    prt_misc_des_17: None | str | Unset = UNSET
    prt_misc_des_18: None | str | Unset = UNSET
    prt_misc_des_19: None | str | Unset = UNSET
    prt_misc_des_20: None | str | Unset = UNSET
    mca_misc_des_1: None | str | Unset = UNSET
    mca_misc_des_2: None | str | Unset = UNSET
    mca_misc_des_3: None | str | Unset = UNSET
    mca_misc_des_4: None | str | Unset = UNSET
    mca_misc_des_5: None | str | Unset = UNSET
    lbr_misc_des_1: None | str | Unset = UNSET
    lbr_misc_des_2: None | str | Unset = UNSET
    lbr_misc_des_3: None | str | Unset = UNSET
    lbr_misc_des_4: None | str | Unset = UNSET
    lbr_misc_des_5: None | str | Unset = UNSET
    corp_misc_des_1: None | str | Unset = UNSET
    corp_misc_des_2: None | str | Unset = UNSET
    corp_misc_des_3: None | str | Unset = UNSET
    corp_misc_des_4: None | str | Unset = UNSET
    corp_misc_des_5: None | str | Unset = UNSET
    corp_misc_des_6: None | str | Unset = UNSET
    corp_misc_des_7: None | str | Unset = UNSET
    corp_misc_des_8: None | str | Unset = UNSET
    corp_misc_des_9: None | str | Unset = UNSET
    corp_misc_des_10: None | str | Unset = UNSET
    corp_misc_des_11: None | str | Unset = UNSET
    corp_misc_des_12: None | str | Unset = UNSET
    corp_misc_des_13: None | str | Unset = UNSET
    corp_misc_des_14: None | str | Unset = UNSET
    corp_misc_des_15: None | str | Unset = UNSET
    corp_misc_des_16: None | str | Unset = UNSET
    corp_misc_des_17: None | str | Unset = UNSET
    corp_misc_des_18: None | str | Unset = UNSET
    corp_misc_des_19: None | str | Unset = UNSET
    corp_misc_des_20: None | str | Unset = UNSET
    brn_misc_des_1: None | str | Unset = UNSET
    brn_misc_des_2: None | str | Unset = UNSET
    brn_misc_des_3: None | str | Unset = UNSET
    brn_misc_des_4: None | str | Unset = UNSET
    brn_misc_des_5: None | str | Unset = UNSET
    brn_misc_des_6: None | str | Unset = UNSET
    brn_misc_des_7: None | str | Unset = UNSET
    brn_misc_des_8: None | str | Unset = UNSET
    brn_misc_des_9: None | str | Unset = UNSET
    brn_misc_des_10: None | str | Unset = UNSET
    brn_misc_des_11: None | str | Unset = UNSET
    brn_misc_des_12: None | str | Unset = UNSET
    brn_misc_des_13: None | str | Unset = UNSET
    brn_misc_des_14: None | str | Unset = UNSET
    brn_misc_des_15: None | str | Unset = UNSET
    brn_misc_des_16: None | str | Unset = UNSET
    brn_misc_des_17: None | str | Unset = UNSET
    brn_misc_des_18: None | str | Unset = UNSET
    brn_misc_des_19: None | str | Unset = UNSET
    brn_misc_des_20: None | str | Unset = UNSET
    unt_id_auto: int | Unset = UNSET
    unt_id_last: int | Unset = UNSET
    unt_misc_des_1: None | str | Unset = UNSET
    unt_misc_des_2: None | str | Unset = UNSET
    unt_misc_des_3: None | str | Unset = UNSET
    unt_misc_des_4: None | str | Unset = UNSET
    unt_misc_des_5: None | str | Unset = UNSET
    unt_misc_des_6: None | str | Unset = UNSET
    unt_misc_des_7: None | str | Unset = UNSET
    unt_misc_des_8: None | str | Unset = UNSET
    unt_misc_des_9: None | str | Unset = UNSET
    unt_misc_des_10: None | str | Unset = UNSET
    unt_misc_des_11: None | str | Unset = UNSET
    unt_misc_des_12: None | str | Unset = UNSET
    unt_misc_des_13: None | str | Unset = UNSET
    unt_misc_des_14: None | str | Unset = UNSET
    unt_misc_des_15: None | str | Unset = UNSET
    unt_misc_des_16: None | str | Unset = UNSET
    unt_misc_des_17: None | str | Unset = UNSET
    unt_misc_des_18: None | str | Unset = UNSET
    unt_misc_des_19: None | str | Unset = UNSET
    unt_misc_des_20: None | str | Unset = UNSET
    unt_misc_des_21: None | str | Unset = UNSET
    unt_misc_des_22: None | str | Unset = UNSET
    unt_misc_des_23: None | str | Unset = UNSET
    unt_misc_des_24: None | str | Unset = UNSET
    unt_misc_des_25: None | str | Unset = UNSET
    unt_misc_des_26: None | str | Unset = UNSET
    unt_misc_des_27: None | str | Unset = UNSET
    unt_misc_des_28: None | str | Unset = UNSET
    unt_misc_des_29: None | str | Unset = UNSET
    unt_misc_des_30: None | str | Unset = UNSET
    unt_misc_des_31: None | str | Unset = UNSET
    unt_misc_des_32: None | str | Unset = UNSET
    unt_misc_des_33: None | str | Unset = UNSET
    unt_misc_des_34: None | str | Unset = UNSET
    unt_misc_des_35: None | str | Unset = UNSET
    unt_misc_des_36: None | str | Unset = UNSET
    unt_misc_des_37: None | str | Unset = UNSET
    unt_misc_des_38: None | str | Unset = UNSET
    unt_misc_des_39: None | str | Unset = UNSET
    unt_misc_des_40: None | str | Unset = UNSET
    sls_misc_des_1: None | str | Unset = UNSET
    sls_misc_des_2: None | str | Unset = UNSET
    sls_misc_des_3: None | str | Unset = UNSET
    sls_misc_des_4: None | str | Unset = UNSET
    sls_misc_des_5: None | str | Unset = UNSET
    sls_misc_des_6: None | str | Unset = UNSET
    sls_misc_des_7: None | str | Unset = UNSET
    sls_misc_des_8: None | str | Unset = UNSET
    sls_misc_des_9: None | str | Unset = UNSET
    sls_misc_des_10: None | str | Unset = UNSET
    sls_misc_des_11: None | str | Unset = UNSET
    sls_misc_des_12: None | str | Unset = UNSET
    sls_misc_des_13: None | str | Unset = UNSET
    sls_misc_des_14: None | str | Unset = UNSET
    sls_misc_des_15: None | str | Unset = UNSET
    sls_misc_des_16: None | str | Unset = UNSET
    sls_misc_des_17: None | str | Unset = UNSET
    sls_misc_des_18: None | str | Unset = UNSET
    sls_misc_des_19: None | str | Unset = UNSET
    sls_misc_des_20: None | str | Unset = UNSET
    sls_misc_des_21: None | str | Unset = UNSET
    sls_misc_des_22: None | str | Unset = UNSET
    sls_misc_des_23: None | str | Unset = UNSET
    sls_misc_des_24: None | str | Unset = UNSET
    sls_misc_des_25: None | str | Unset = UNSET
    sls_misc_des_26: None | str | Unset = UNSET
    sls_misc_des_27: None | str | Unset = UNSET
    sls_misc_des_28: None | str | Unset = UNSET
    sls_misc_des_29: None | str | Unset = UNSET
    sls_misc_des_30: None | str | Unset = UNSET
    sls_misc_des_31: None | str | Unset = UNSET
    sls_misc_des_32: None | str | Unset = UNSET
    sls_misc_des_33: None | str | Unset = UNSET
    sls_misc_des_34: None | str | Unset = UNSET
    sls_misc_des_35: None | str | Unset = UNSET
    sls_misc_des_36: None | str | Unset = UNSET
    sls_misc_des_37: None | str | Unset = UNSET
    sls_misc_des_38: None | str | Unset = UNSET
    sls_misc_des_39: None | str | Unset = UNSET
    sls_misc_des_40: None | str | Unset = UNSET
    country_code: int | Unset = UNSET
    tax_des_1: None | str | Unset = UNSET
    tax_des_2: None | str | Unset = UNSET
    mls_misc_des_1: None | str | Unset = UNSET
    mls_misc_des_2: None | str | Unset = UNSET
    mls_misc_des_3: None | str | Unset = UNSET
    mls_misc_des_4: None | str | Unset = UNSET
    mls_misc_des_5: None | str | Unset = UNSET
    mls_misc_des_6: None | str | Unset = UNSET
    mls_misc_des_7: None | str | Unset = UNSET
    mls_misc_des_8: None | str | Unset = UNSET
    mls_misc_des_9: None | str | Unset = UNSET
    mls_misc_des_10: None | str | Unset = UNSET
    mls_misc_des_11: None | str | Unset = UNSET
    mls_misc_des_12: None | str | Unset = UNSET
    mls_misc_des_13: None | str | Unset = UNSET
    mls_misc_des_14: None | str | Unset = UNSET
    mls_misc_des_15: None | str | Unset = UNSET
    mls_misc_des_16: None | str | Unset = UNSET
    mls_misc_des_17: None | str | Unset = UNSET
    mls_misc_des_18: None | str | Unset = UNSET
    mls_misc_des_19: None | str | Unset = UNSET
    mls_misc_des_20: None | str | Unset = UNSET
    mls_vin_misc_des_1: None | str | Unset = UNSET
    mls_vin_misc_des_2: None | str | Unset = UNSET
    mls_vin_misc_des_3: None | str | Unset = UNSET
    mls_vin_misc_des_4: None | str | Unset = UNSET
    mls_vin_misc_des_5: None | str | Unset = UNSET
    mls_vin_misc_des_6: None | str | Unset = UNSET
    mls_vin_misc_des_7: None | str | Unset = UNSET
    mls_vin_misc_des_8: None | str | Unset = UNSET
    mls_vin_misc_des_9: None | str | Unset = UNSET
    mls_vin_misc_des_10: None | str | Unset = UNSET
    mls_vin_misc_des_11: None | str | Unset = UNSET
    mls_vin_misc_des_12: None | str | Unset = UNSET
    mls_vin_misc_des_13: None | str | Unset = UNSET
    mls_vin_misc_des_14: None | str | Unset = UNSET
    mls_vin_misc_des_15: None | str | Unset = UNSET
    mls_vin_misc_des_16: None | str | Unset = UNSET
    mls_vin_misc_des_17: None | str | Unset = UNSET
    mls_vin_misc_des_18: None | str | Unset = UNSET
    mls_vin_misc_des_19: None | str | Unset = UNSET
    mls_vin_misc_des_20: None | str | Unset = UNSET
    exchange_rate_pur: float | Unset = UNSET
    exchange_rate_sls: float | Unset = UNSET
    ast_id_auto: int | Unset = UNSET
    ast_id_last: int | Unset = UNSET
    ast_misc_des_1: None | str | Unset = UNSET
    ast_misc_des_2: None | str | Unset = UNSET
    ast_misc_des_3: None | str | Unset = UNSET
    ast_misc_des_4: None | str | Unset = UNSET
    ast_misc_des_5: None | str | Unset = UNSET
    ast_misc_des_6: None | str | Unset = UNSET
    ast_misc_des_7: None | str | Unset = UNSET
    ast_misc_des_8: None | str | Unset = UNSET
    ast_misc_des_9: None | str | Unset = UNSET
    ast_misc_des_10: None | str | Unset = UNSET
    ast_misc_des_11: None | str | Unset = UNSET
    ast_misc_des_12: None | str | Unset = UNSET
    ast_misc_des_13: None | str | Unset = UNSET
    ast_misc_des_14: None | str | Unset = UNSET
    ast_misc_des_15: None | str | Unset = UNSET
    ast_misc_des_16: None | str | Unset = UNSET
    ast_misc_des_17: None | str | Unset = UNSET
    ast_misc_des_18: None | str | Unset = UNSET
    ast_misc_des_19: None | str | Unset = UNSET
    ast_misc_des_20: None | str | Unset = UNSET
    azure_ad_client_id: None | str | Unset = UNSET
    azure_ad_tenant_id: None | str | Unset = UNSET
    azure_ad_instance: None | str | Unset = UNSET
    precision_parts: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        serial_nbr: None | str | Unset
        if isinstance(self.serial_nbr, Unset):
            serial_nbr = UNSET
        else:
            serial_nbr = self.serial_nbr

        generation_delimiter: None | str | Unset
        if isinstance(self.generation_delimiter, Unset):
            generation_delimiter = UNSET
        else:
            generation_delimiter = self.generation_delimiter

        emp_id_auto = self.emp_id_auto

        emp_id_last = self.emp_id_last

        emp_misc_des_1: None | str | Unset
        if isinstance(self.emp_misc_des_1, Unset):
            emp_misc_des_1 = UNSET
        else:
            emp_misc_des_1 = self.emp_misc_des_1

        emp_misc_des_2: None | str | Unset
        if isinstance(self.emp_misc_des_2, Unset):
            emp_misc_des_2 = UNSET
        else:
            emp_misc_des_2 = self.emp_misc_des_2

        emp_misc_des_3: None | str | Unset
        if isinstance(self.emp_misc_des_3, Unset):
            emp_misc_des_3 = UNSET
        else:
            emp_misc_des_3 = self.emp_misc_des_3

        emp_misc_des_4: None | str | Unset
        if isinstance(self.emp_misc_des_4, Unset):
            emp_misc_des_4 = UNSET
        else:
            emp_misc_des_4 = self.emp_misc_des_4

        emp_misc_des_5: None | str | Unset
        if isinstance(self.emp_misc_des_5, Unset):
            emp_misc_des_5 = UNSET
        else:
            emp_misc_des_5 = self.emp_misc_des_5

        cus_id_auto = self.cus_id_auto

        cus_id_last = self.cus_id_last

        cus_misc_des_1: None | str | Unset
        if isinstance(self.cus_misc_des_1, Unset):
            cus_misc_des_1 = UNSET
        else:
            cus_misc_des_1 = self.cus_misc_des_1

        cus_misc_des_2: None | str | Unset
        if isinstance(self.cus_misc_des_2, Unset):
            cus_misc_des_2 = UNSET
        else:
            cus_misc_des_2 = self.cus_misc_des_2

        cus_misc_des_3: None | str | Unset
        if isinstance(self.cus_misc_des_3, Unset):
            cus_misc_des_3 = UNSET
        else:
            cus_misc_des_3 = self.cus_misc_des_3

        cus_misc_des_4: None | str | Unset
        if isinstance(self.cus_misc_des_4, Unset):
            cus_misc_des_4 = UNSET
        else:
            cus_misc_des_4 = self.cus_misc_des_4

        cus_misc_des_5: None | str | Unset
        if isinstance(self.cus_misc_des_5, Unset):
            cus_misc_des_5 = UNSET
        else:
            cus_misc_des_5 = self.cus_misc_des_5

        cus_misc_des_6: None | str | Unset
        if isinstance(self.cus_misc_des_6, Unset):
            cus_misc_des_6 = UNSET
        else:
            cus_misc_des_6 = self.cus_misc_des_6

        cus_misc_des_7: None | str | Unset
        if isinstance(self.cus_misc_des_7, Unset):
            cus_misc_des_7 = UNSET
        else:
            cus_misc_des_7 = self.cus_misc_des_7

        cus_misc_des_8: None | str | Unset
        if isinstance(self.cus_misc_des_8, Unset):
            cus_misc_des_8 = UNSET
        else:
            cus_misc_des_8 = self.cus_misc_des_8

        cus_misc_des_9: None | str | Unset
        if isinstance(self.cus_misc_des_9, Unset):
            cus_misc_des_9 = UNSET
        else:
            cus_misc_des_9 = self.cus_misc_des_9

        cus_misc_des_10: None | str | Unset
        if isinstance(self.cus_misc_des_10, Unset):
            cus_misc_des_10 = UNSET
        else:
            cus_misc_des_10 = self.cus_misc_des_10

        cus_misc_des_11: None | str | Unset
        if isinstance(self.cus_misc_des_11, Unset):
            cus_misc_des_11 = UNSET
        else:
            cus_misc_des_11 = self.cus_misc_des_11

        cus_misc_des_12: None | str | Unset
        if isinstance(self.cus_misc_des_12, Unset):
            cus_misc_des_12 = UNSET
        else:
            cus_misc_des_12 = self.cus_misc_des_12

        cus_misc_des_13: None | str | Unset
        if isinstance(self.cus_misc_des_13, Unset):
            cus_misc_des_13 = UNSET
        else:
            cus_misc_des_13 = self.cus_misc_des_13

        cus_misc_des_14: None | str | Unset
        if isinstance(self.cus_misc_des_14, Unset):
            cus_misc_des_14 = UNSET
        else:
            cus_misc_des_14 = self.cus_misc_des_14

        cus_misc_des_15: None | str | Unset
        if isinstance(self.cus_misc_des_15, Unset):
            cus_misc_des_15 = UNSET
        else:
            cus_misc_des_15 = self.cus_misc_des_15

        cus_misc_des_16: None | str | Unset
        if isinstance(self.cus_misc_des_16, Unset):
            cus_misc_des_16 = UNSET
        else:
            cus_misc_des_16 = self.cus_misc_des_16

        cus_misc_des_17: None | str | Unset
        if isinstance(self.cus_misc_des_17, Unset):
            cus_misc_des_17 = UNSET
        else:
            cus_misc_des_17 = self.cus_misc_des_17

        cus_misc_des_18: None | str | Unset
        if isinstance(self.cus_misc_des_18, Unset):
            cus_misc_des_18 = UNSET
        else:
            cus_misc_des_18 = self.cus_misc_des_18

        cus_misc_des_19: None | str | Unset
        if isinstance(self.cus_misc_des_19, Unset):
            cus_misc_des_19 = UNSET
        else:
            cus_misc_des_19 = self.cus_misc_des_19

        cus_misc_des_20: None | str | Unset
        if isinstance(self.cus_misc_des_20, Unset):
            cus_misc_des_20 = UNSET
        else:
            cus_misc_des_20 = self.cus_misc_des_20

        ven_id_auto = self.ven_id_auto

        ven_id_last = self.ven_id_last

        ven_misc_des_1: None | str | Unset
        if isinstance(self.ven_misc_des_1, Unset):
            ven_misc_des_1 = UNSET
        else:
            ven_misc_des_1 = self.ven_misc_des_1

        ven_misc_des_2: None | str | Unset
        if isinstance(self.ven_misc_des_2, Unset):
            ven_misc_des_2 = UNSET
        else:
            ven_misc_des_2 = self.ven_misc_des_2

        ven_misc_des_3: None | str | Unset
        if isinstance(self.ven_misc_des_3, Unset):
            ven_misc_des_3 = UNSET
        else:
            ven_misc_des_3 = self.ven_misc_des_3

        ven_misc_des_4: None | str | Unset
        if isinstance(self.ven_misc_des_4, Unset):
            ven_misc_des_4 = UNSET
        else:
            ven_misc_des_4 = self.ven_misc_des_4

        ven_misc_des_5: None | str | Unset
        if isinstance(self.ven_misc_des_5, Unset):
            ven_misc_des_5 = UNSET
        else:
            ven_misc_des_5 = self.ven_misc_des_5

        prt_misc_des_1: None | str | Unset
        if isinstance(self.prt_misc_des_1, Unset):
            prt_misc_des_1 = UNSET
        else:
            prt_misc_des_1 = self.prt_misc_des_1

        prt_misc_des_2: None | str | Unset
        if isinstance(self.prt_misc_des_2, Unset):
            prt_misc_des_2 = UNSET
        else:
            prt_misc_des_2 = self.prt_misc_des_2

        prt_misc_des_3: None | str | Unset
        if isinstance(self.prt_misc_des_3, Unset):
            prt_misc_des_3 = UNSET
        else:
            prt_misc_des_3 = self.prt_misc_des_3

        prt_misc_des_4: None | str | Unset
        if isinstance(self.prt_misc_des_4, Unset):
            prt_misc_des_4 = UNSET
        else:
            prt_misc_des_4 = self.prt_misc_des_4

        prt_misc_des_5: None | str | Unset
        if isinstance(self.prt_misc_des_5, Unset):
            prt_misc_des_5 = UNSET
        else:
            prt_misc_des_5 = self.prt_misc_des_5

        prt_misc_des_6: None | str | Unset
        if isinstance(self.prt_misc_des_6, Unset):
            prt_misc_des_6 = UNSET
        else:
            prt_misc_des_6 = self.prt_misc_des_6

        prt_misc_des_7: None | str | Unset
        if isinstance(self.prt_misc_des_7, Unset):
            prt_misc_des_7 = UNSET
        else:
            prt_misc_des_7 = self.prt_misc_des_7

        prt_misc_des_8: None | str | Unset
        if isinstance(self.prt_misc_des_8, Unset):
            prt_misc_des_8 = UNSET
        else:
            prt_misc_des_8 = self.prt_misc_des_8

        prt_misc_des_9: None | str | Unset
        if isinstance(self.prt_misc_des_9, Unset):
            prt_misc_des_9 = UNSET
        else:
            prt_misc_des_9 = self.prt_misc_des_9

        prt_misc_des_10: None | str | Unset
        if isinstance(self.prt_misc_des_10, Unset):
            prt_misc_des_10 = UNSET
        else:
            prt_misc_des_10 = self.prt_misc_des_10

        prt_misc_des_11: None | str | Unset
        if isinstance(self.prt_misc_des_11, Unset):
            prt_misc_des_11 = UNSET
        else:
            prt_misc_des_11 = self.prt_misc_des_11

        prt_misc_des_12: None | str | Unset
        if isinstance(self.prt_misc_des_12, Unset):
            prt_misc_des_12 = UNSET
        else:
            prt_misc_des_12 = self.prt_misc_des_12

        prt_misc_des_13: None | str | Unset
        if isinstance(self.prt_misc_des_13, Unset):
            prt_misc_des_13 = UNSET
        else:
            prt_misc_des_13 = self.prt_misc_des_13

        prt_misc_des_14: None | str | Unset
        if isinstance(self.prt_misc_des_14, Unset):
            prt_misc_des_14 = UNSET
        else:
            prt_misc_des_14 = self.prt_misc_des_14

        prt_misc_des_15: None | str | Unset
        if isinstance(self.prt_misc_des_15, Unset):
            prt_misc_des_15 = UNSET
        else:
            prt_misc_des_15 = self.prt_misc_des_15

        prt_misc_des_16: None | str | Unset
        if isinstance(self.prt_misc_des_16, Unset):
            prt_misc_des_16 = UNSET
        else:
            prt_misc_des_16 = self.prt_misc_des_16

        prt_misc_des_17: None | str | Unset
        if isinstance(self.prt_misc_des_17, Unset):
            prt_misc_des_17 = UNSET
        else:
            prt_misc_des_17 = self.prt_misc_des_17

        prt_misc_des_18: None | str | Unset
        if isinstance(self.prt_misc_des_18, Unset):
            prt_misc_des_18 = UNSET
        else:
            prt_misc_des_18 = self.prt_misc_des_18

        prt_misc_des_19: None | str | Unset
        if isinstance(self.prt_misc_des_19, Unset):
            prt_misc_des_19 = UNSET
        else:
            prt_misc_des_19 = self.prt_misc_des_19

        prt_misc_des_20: None | str | Unset
        if isinstance(self.prt_misc_des_20, Unset):
            prt_misc_des_20 = UNSET
        else:
            prt_misc_des_20 = self.prt_misc_des_20

        mca_misc_des_1: None | str | Unset
        if isinstance(self.mca_misc_des_1, Unset):
            mca_misc_des_1 = UNSET
        else:
            mca_misc_des_1 = self.mca_misc_des_1

        mca_misc_des_2: None | str | Unset
        if isinstance(self.mca_misc_des_2, Unset):
            mca_misc_des_2 = UNSET
        else:
            mca_misc_des_2 = self.mca_misc_des_2

        mca_misc_des_3: None | str | Unset
        if isinstance(self.mca_misc_des_3, Unset):
            mca_misc_des_3 = UNSET
        else:
            mca_misc_des_3 = self.mca_misc_des_3

        mca_misc_des_4: None | str | Unset
        if isinstance(self.mca_misc_des_4, Unset):
            mca_misc_des_4 = UNSET
        else:
            mca_misc_des_4 = self.mca_misc_des_4

        mca_misc_des_5: None | str | Unset
        if isinstance(self.mca_misc_des_5, Unset):
            mca_misc_des_5 = UNSET
        else:
            mca_misc_des_5 = self.mca_misc_des_5

        lbr_misc_des_1: None | str | Unset
        if isinstance(self.lbr_misc_des_1, Unset):
            lbr_misc_des_1 = UNSET
        else:
            lbr_misc_des_1 = self.lbr_misc_des_1

        lbr_misc_des_2: None | str | Unset
        if isinstance(self.lbr_misc_des_2, Unset):
            lbr_misc_des_2 = UNSET
        else:
            lbr_misc_des_2 = self.lbr_misc_des_2

        lbr_misc_des_3: None | str | Unset
        if isinstance(self.lbr_misc_des_3, Unset):
            lbr_misc_des_3 = UNSET
        else:
            lbr_misc_des_3 = self.lbr_misc_des_3

        lbr_misc_des_4: None | str | Unset
        if isinstance(self.lbr_misc_des_4, Unset):
            lbr_misc_des_4 = UNSET
        else:
            lbr_misc_des_4 = self.lbr_misc_des_4

        lbr_misc_des_5: None | str | Unset
        if isinstance(self.lbr_misc_des_5, Unset):
            lbr_misc_des_5 = UNSET
        else:
            lbr_misc_des_5 = self.lbr_misc_des_5

        corp_misc_des_1: None | str | Unset
        if isinstance(self.corp_misc_des_1, Unset):
            corp_misc_des_1 = UNSET
        else:
            corp_misc_des_1 = self.corp_misc_des_1

        corp_misc_des_2: None | str | Unset
        if isinstance(self.corp_misc_des_2, Unset):
            corp_misc_des_2 = UNSET
        else:
            corp_misc_des_2 = self.corp_misc_des_2

        corp_misc_des_3: None | str | Unset
        if isinstance(self.corp_misc_des_3, Unset):
            corp_misc_des_3 = UNSET
        else:
            corp_misc_des_3 = self.corp_misc_des_3

        corp_misc_des_4: None | str | Unset
        if isinstance(self.corp_misc_des_4, Unset):
            corp_misc_des_4 = UNSET
        else:
            corp_misc_des_4 = self.corp_misc_des_4

        corp_misc_des_5: None | str | Unset
        if isinstance(self.corp_misc_des_5, Unset):
            corp_misc_des_5 = UNSET
        else:
            corp_misc_des_5 = self.corp_misc_des_5

        corp_misc_des_6: None | str | Unset
        if isinstance(self.corp_misc_des_6, Unset):
            corp_misc_des_6 = UNSET
        else:
            corp_misc_des_6 = self.corp_misc_des_6

        corp_misc_des_7: None | str | Unset
        if isinstance(self.corp_misc_des_7, Unset):
            corp_misc_des_7 = UNSET
        else:
            corp_misc_des_7 = self.corp_misc_des_7

        corp_misc_des_8: None | str | Unset
        if isinstance(self.corp_misc_des_8, Unset):
            corp_misc_des_8 = UNSET
        else:
            corp_misc_des_8 = self.corp_misc_des_8

        corp_misc_des_9: None | str | Unset
        if isinstance(self.corp_misc_des_9, Unset):
            corp_misc_des_9 = UNSET
        else:
            corp_misc_des_9 = self.corp_misc_des_9

        corp_misc_des_10: None | str | Unset
        if isinstance(self.corp_misc_des_10, Unset):
            corp_misc_des_10 = UNSET
        else:
            corp_misc_des_10 = self.corp_misc_des_10

        corp_misc_des_11: None | str | Unset
        if isinstance(self.corp_misc_des_11, Unset):
            corp_misc_des_11 = UNSET
        else:
            corp_misc_des_11 = self.corp_misc_des_11

        corp_misc_des_12: None | str | Unset
        if isinstance(self.corp_misc_des_12, Unset):
            corp_misc_des_12 = UNSET
        else:
            corp_misc_des_12 = self.corp_misc_des_12

        corp_misc_des_13: None | str | Unset
        if isinstance(self.corp_misc_des_13, Unset):
            corp_misc_des_13 = UNSET
        else:
            corp_misc_des_13 = self.corp_misc_des_13

        corp_misc_des_14: None | str | Unset
        if isinstance(self.corp_misc_des_14, Unset):
            corp_misc_des_14 = UNSET
        else:
            corp_misc_des_14 = self.corp_misc_des_14

        corp_misc_des_15: None | str | Unset
        if isinstance(self.corp_misc_des_15, Unset):
            corp_misc_des_15 = UNSET
        else:
            corp_misc_des_15 = self.corp_misc_des_15

        corp_misc_des_16: None | str | Unset
        if isinstance(self.corp_misc_des_16, Unset):
            corp_misc_des_16 = UNSET
        else:
            corp_misc_des_16 = self.corp_misc_des_16

        corp_misc_des_17: None | str | Unset
        if isinstance(self.corp_misc_des_17, Unset):
            corp_misc_des_17 = UNSET
        else:
            corp_misc_des_17 = self.corp_misc_des_17

        corp_misc_des_18: None | str | Unset
        if isinstance(self.corp_misc_des_18, Unset):
            corp_misc_des_18 = UNSET
        else:
            corp_misc_des_18 = self.corp_misc_des_18

        corp_misc_des_19: None | str | Unset
        if isinstance(self.corp_misc_des_19, Unset):
            corp_misc_des_19 = UNSET
        else:
            corp_misc_des_19 = self.corp_misc_des_19

        corp_misc_des_20: None | str | Unset
        if isinstance(self.corp_misc_des_20, Unset):
            corp_misc_des_20 = UNSET
        else:
            corp_misc_des_20 = self.corp_misc_des_20

        brn_misc_des_1: None | str | Unset
        if isinstance(self.brn_misc_des_1, Unset):
            brn_misc_des_1 = UNSET
        else:
            brn_misc_des_1 = self.brn_misc_des_1

        brn_misc_des_2: None | str | Unset
        if isinstance(self.brn_misc_des_2, Unset):
            brn_misc_des_2 = UNSET
        else:
            brn_misc_des_2 = self.brn_misc_des_2

        brn_misc_des_3: None | str | Unset
        if isinstance(self.brn_misc_des_3, Unset):
            brn_misc_des_3 = UNSET
        else:
            brn_misc_des_3 = self.brn_misc_des_3

        brn_misc_des_4: None | str | Unset
        if isinstance(self.brn_misc_des_4, Unset):
            brn_misc_des_4 = UNSET
        else:
            brn_misc_des_4 = self.brn_misc_des_4

        brn_misc_des_5: None | str | Unset
        if isinstance(self.brn_misc_des_5, Unset):
            brn_misc_des_5 = UNSET
        else:
            brn_misc_des_5 = self.brn_misc_des_5

        brn_misc_des_6: None | str | Unset
        if isinstance(self.brn_misc_des_6, Unset):
            brn_misc_des_6 = UNSET
        else:
            brn_misc_des_6 = self.brn_misc_des_6

        brn_misc_des_7: None | str | Unset
        if isinstance(self.brn_misc_des_7, Unset):
            brn_misc_des_7 = UNSET
        else:
            brn_misc_des_7 = self.brn_misc_des_7

        brn_misc_des_8: None | str | Unset
        if isinstance(self.brn_misc_des_8, Unset):
            brn_misc_des_8 = UNSET
        else:
            brn_misc_des_8 = self.brn_misc_des_8

        brn_misc_des_9: None | str | Unset
        if isinstance(self.brn_misc_des_9, Unset):
            brn_misc_des_9 = UNSET
        else:
            brn_misc_des_9 = self.brn_misc_des_9

        brn_misc_des_10: None | str | Unset
        if isinstance(self.brn_misc_des_10, Unset):
            brn_misc_des_10 = UNSET
        else:
            brn_misc_des_10 = self.brn_misc_des_10

        brn_misc_des_11: None | str | Unset
        if isinstance(self.brn_misc_des_11, Unset):
            brn_misc_des_11 = UNSET
        else:
            brn_misc_des_11 = self.brn_misc_des_11

        brn_misc_des_12: None | str | Unset
        if isinstance(self.brn_misc_des_12, Unset):
            brn_misc_des_12 = UNSET
        else:
            brn_misc_des_12 = self.brn_misc_des_12

        brn_misc_des_13: None | str | Unset
        if isinstance(self.brn_misc_des_13, Unset):
            brn_misc_des_13 = UNSET
        else:
            brn_misc_des_13 = self.brn_misc_des_13

        brn_misc_des_14: None | str | Unset
        if isinstance(self.brn_misc_des_14, Unset):
            brn_misc_des_14 = UNSET
        else:
            brn_misc_des_14 = self.brn_misc_des_14

        brn_misc_des_15: None | str | Unset
        if isinstance(self.brn_misc_des_15, Unset):
            brn_misc_des_15 = UNSET
        else:
            brn_misc_des_15 = self.brn_misc_des_15

        brn_misc_des_16: None | str | Unset
        if isinstance(self.brn_misc_des_16, Unset):
            brn_misc_des_16 = UNSET
        else:
            brn_misc_des_16 = self.brn_misc_des_16

        brn_misc_des_17: None | str | Unset
        if isinstance(self.brn_misc_des_17, Unset):
            brn_misc_des_17 = UNSET
        else:
            brn_misc_des_17 = self.brn_misc_des_17

        brn_misc_des_18: None | str | Unset
        if isinstance(self.brn_misc_des_18, Unset):
            brn_misc_des_18 = UNSET
        else:
            brn_misc_des_18 = self.brn_misc_des_18

        brn_misc_des_19: None | str | Unset
        if isinstance(self.brn_misc_des_19, Unset):
            brn_misc_des_19 = UNSET
        else:
            brn_misc_des_19 = self.brn_misc_des_19

        brn_misc_des_20: None | str | Unset
        if isinstance(self.brn_misc_des_20, Unset):
            brn_misc_des_20 = UNSET
        else:
            brn_misc_des_20 = self.brn_misc_des_20

        unt_id_auto = self.unt_id_auto

        unt_id_last = self.unt_id_last

        unt_misc_des_1: None | str | Unset
        if isinstance(self.unt_misc_des_1, Unset):
            unt_misc_des_1 = UNSET
        else:
            unt_misc_des_1 = self.unt_misc_des_1

        unt_misc_des_2: None | str | Unset
        if isinstance(self.unt_misc_des_2, Unset):
            unt_misc_des_2 = UNSET
        else:
            unt_misc_des_2 = self.unt_misc_des_2

        unt_misc_des_3: None | str | Unset
        if isinstance(self.unt_misc_des_3, Unset):
            unt_misc_des_3 = UNSET
        else:
            unt_misc_des_3 = self.unt_misc_des_3

        unt_misc_des_4: None | str | Unset
        if isinstance(self.unt_misc_des_4, Unset):
            unt_misc_des_4 = UNSET
        else:
            unt_misc_des_4 = self.unt_misc_des_4

        unt_misc_des_5: None | str | Unset
        if isinstance(self.unt_misc_des_5, Unset):
            unt_misc_des_5 = UNSET
        else:
            unt_misc_des_5 = self.unt_misc_des_5

        unt_misc_des_6: None | str | Unset
        if isinstance(self.unt_misc_des_6, Unset):
            unt_misc_des_6 = UNSET
        else:
            unt_misc_des_6 = self.unt_misc_des_6

        unt_misc_des_7: None | str | Unset
        if isinstance(self.unt_misc_des_7, Unset):
            unt_misc_des_7 = UNSET
        else:
            unt_misc_des_7 = self.unt_misc_des_7

        unt_misc_des_8: None | str | Unset
        if isinstance(self.unt_misc_des_8, Unset):
            unt_misc_des_8 = UNSET
        else:
            unt_misc_des_8 = self.unt_misc_des_8

        unt_misc_des_9: None | str | Unset
        if isinstance(self.unt_misc_des_9, Unset):
            unt_misc_des_9 = UNSET
        else:
            unt_misc_des_9 = self.unt_misc_des_9

        unt_misc_des_10: None | str | Unset
        if isinstance(self.unt_misc_des_10, Unset):
            unt_misc_des_10 = UNSET
        else:
            unt_misc_des_10 = self.unt_misc_des_10

        unt_misc_des_11: None | str | Unset
        if isinstance(self.unt_misc_des_11, Unset):
            unt_misc_des_11 = UNSET
        else:
            unt_misc_des_11 = self.unt_misc_des_11

        unt_misc_des_12: None | str | Unset
        if isinstance(self.unt_misc_des_12, Unset):
            unt_misc_des_12 = UNSET
        else:
            unt_misc_des_12 = self.unt_misc_des_12

        unt_misc_des_13: None | str | Unset
        if isinstance(self.unt_misc_des_13, Unset):
            unt_misc_des_13 = UNSET
        else:
            unt_misc_des_13 = self.unt_misc_des_13

        unt_misc_des_14: None | str | Unset
        if isinstance(self.unt_misc_des_14, Unset):
            unt_misc_des_14 = UNSET
        else:
            unt_misc_des_14 = self.unt_misc_des_14

        unt_misc_des_15: None | str | Unset
        if isinstance(self.unt_misc_des_15, Unset):
            unt_misc_des_15 = UNSET
        else:
            unt_misc_des_15 = self.unt_misc_des_15

        unt_misc_des_16: None | str | Unset
        if isinstance(self.unt_misc_des_16, Unset):
            unt_misc_des_16 = UNSET
        else:
            unt_misc_des_16 = self.unt_misc_des_16

        unt_misc_des_17: None | str | Unset
        if isinstance(self.unt_misc_des_17, Unset):
            unt_misc_des_17 = UNSET
        else:
            unt_misc_des_17 = self.unt_misc_des_17

        unt_misc_des_18: None | str | Unset
        if isinstance(self.unt_misc_des_18, Unset):
            unt_misc_des_18 = UNSET
        else:
            unt_misc_des_18 = self.unt_misc_des_18

        unt_misc_des_19: None | str | Unset
        if isinstance(self.unt_misc_des_19, Unset):
            unt_misc_des_19 = UNSET
        else:
            unt_misc_des_19 = self.unt_misc_des_19

        unt_misc_des_20: None | str | Unset
        if isinstance(self.unt_misc_des_20, Unset):
            unt_misc_des_20 = UNSET
        else:
            unt_misc_des_20 = self.unt_misc_des_20

        unt_misc_des_21: None | str | Unset
        if isinstance(self.unt_misc_des_21, Unset):
            unt_misc_des_21 = UNSET
        else:
            unt_misc_des_21 = self.unt_misc_des_21

        unt_misc_des_22: None | str | Unset
        if isinstance(self.unt_misc_des_22, Unset):
            unt_misc_des_22 = UNSET
        else:
            unt_misc_des_22 = self.unt_misc_des_22

        unt_misc_des_23: None | str | Unset
        if isinstance(self.unt_misc_des_23, Unset):
            unt_misc_des_23 = UNSET
        else:
            unt_misc_des_23 = self.unt_misc_des_23

        unt_misc_des_24: None | str | Unset
        if isinstance(self.unt_misc_des_24, Unset):
            unt_misc_des_24 = UNSET
        else:
            unt_misc_des_24 = self.unt_misc_des_24

        unt_misc_des_25: None | str | Unset
        if isinstance(self.unt_misc_des_25, Unset):
            unt_misc_des_25 = UNSET
        else:
            unt_misc_des_25 = self.unt_misc_des_25

        unt_misc_des_26: None | str | Unset
        if isinstance(self.unt_misc_des_26, Unset):
            unt_misc_des_26 = UNSET
        else:
            unt_misc_des_26 = self.unt_misc_des_26

        unt_misc_des_27: None | str | Unset
        if isinstance(self.unt_misc_des_27, Unset):
            unt_misc_des_27 = UNSET
        else:
            unt_misc_des_27 = self.unt_misc_des_27

        unt_misc_des_28: None | str | Unset
        if isinstance(self.unt_misc_des_28, Unset):
            unt_misc_des_28 = UNSET
        else:
            unt_misc_des_28 = self.unt_misc_des_28

        unt_misc_des_29: None | str | Unset
        if isinstance(self.unt_misc_des_29, Unset):
            unt_misc_des_29 = UNSET
        else:
            unt_misc_des_29 = self.unt_misc_des_29

        unt_misc_des_30: None | str | Unset
        if isinstance(self.unt_misc_des_30, Unset):
            unt_misc_des_30 = UNSET
        else:
            unt_misc_des_30 = self.unt_misc_des_30

        unt_misc_des_31: None | str | Unset
        if isinstance(self.unt_misc_des_31, Unset):
            unt_misc_des_31 = UNSET
        else:
            unt_misc_des_31 = self.unt_misc_des_31

        unt_misc_des_32: None | str | Unset
        if isinstance(self.unt_misc_des_32, Unset):
            unt_misc_des_32 = UNSET
        else:
            unt_misc_des_32 = self.unt_misc_des_32

        unt_misc_des_33: None | str | Unset
        if isinstance(self.unt_misc_des_33, Unset):
            unt_misc_des_33 = UNSET
        else:
            unt_misc_des_33 = self.unt_misc_des_33

        unt_misc_des_34: None | str | Unset
        if isinstance(self.unt_misc_des_34, Unset):
            unt_misc_des_34 = UNSET
        else:
            unt_misc_des_34 = self.unt_misc_des_34

        unt_misc_des_35: None | str | Unset
        if isinstance(self.unt_misc_des_35, Unset):
            unt_misc_des_35 = UNSET
        else:
            unt_misc_des_35 = self.unt_misc_des_35

        unt_misc_des_36: None | str | Unset
        if isinstance(self.unt_misc_des_36, Unset):
            unt_misc_des_36 = UNSET
        else:
            unt_misc_des_36 = self.unt_misc_des_36

        unt_misc_des_37: None | str | Unset
        if isinstance(self.unt_misc_des_37, Unset):
            unt_misc_des_37 = UNSET
        else:
            unt_misc_des_37 = self.unt_misc_des_37

        unt_misc_des_38: None | str | Unset
        if isinstance(self.unt_misc_des_38, Unset):
            unt_misc_des_38 = UNSET
        else:
            unt_misc_des_38 = self.unt_misc_des_38

        unt_misc_des_39: None | str | Unset
        if isinstance(self.unt_misc_des_39, Unset):
            unt_misc_des_39 = UNSET
        else:
            unt_misc_des_39 = self.unt_misc_des_39

        unt_misc_des_40: None | str | Unset
        if isinstance(self.unt_misc_des_40, Unset):
            unt_misc_des_40 = UNSET
        else:
            unt_misc_des_40 = self.unt_misc_des_40

        sls_misc_des_1: None | str | Unset
        if isinstance(self.sls_misc_des_1, Unset):
            sls_misc_des_1 = UNSET
        else:
            sls_misc_des_1 = self.sls_misc_des_1

        sls_misc_des_2: None | str | Unset
        if isinstance(self.sls_misc_des_2, Unset):
            sls_misc_des_2 = UNSET
        else:
            sls_misc_des_2 = self.sls_misc_des_2

        sls_misc_des_3: None | str | Unset
        if isinstance(self.sls_misc_des_3, Unset):
            sls_misc_des_3 = UNSET
        else:
            sls_misc_des_3 = self.sls_misc_des_3

        sls_misc_des_4: None | str | Unset
        if isinstance(self.sls_misc_des_4, Unset):
            sls_misc_des_4 = UNSET
        else:
            sls_misc_des_4 = self.sls_misc_des_4

        sls_misc_des_5: None | str | Unset
        if isinstance(self.sls_misc_des_5, Unset):
            sls_misc_des_5 = UNSET
        else:
            sls_misc_des_5 = self.sls_misc_des_5

        sls_misc_des_6: None | str | Unset
        if isinstance(self.sls_misc_des_6, Unset):
            sls_misc_des_6 = UNSET
        else:
            sls_misc_des_6 = self.sls_misc_des_6

        sls_misc_des_7: None | str | Unset
        if isinstance(self.sls_misc_des_7, Unset):
            sls_misc_des_7 = UNSET
        else:
            sls_misc_des_7 = self.sls_misc_des_7

        sls_misc_des_8: None | str | Unset
        if isinstance(self.sls_misc_des_8, Unset):
            sls_misc_des_8 = UNSET
        else:
            sls_misc_des_8 = self.sls_misc_des_8

        sls_misc_des_9: None | str | Unset
        if isinstance(self.sls_misc_des_9, Unset):
            sls_misc_des_9 = UNSET
        else:
            sls_misc_des_9 = self.sls_misc_des_9

        sls_misc_des_10: None | str | Unset
        if isinstance(self.sls_misc_des_10, Unset):
            sls_misc_des_10 = UNSET
        else:
            sls_misc_des_10 = self.sls_misc_des_10

        sls_misc_des_11: None | str | Unset
        if isinstance(self.sls_misc_des_11, Unset):
            sls_misc_des_11 = UNSET
        else:
            sls_misc_des_11 = self.sls_misc_des_11

        sls_misc_des_12: None | str | Unset
        if isinstance(self.sls_misc_des_12, Unset):
            sls_misc_des_12 = UNSET
        else:
            sls_misc_des_12 = self.sls_misc_des_12

        sls_misc_des_13: None | str | Unset
        if isinstance(self.sls_misc_des_13, Unset):
            sls_misc_des_13 = UNSET
        else:
            sls_misc_des_13 = self.sls_misc_des_13

        sls_misc_des_14: None | str | Unset
        if isinstance(self.sls_misc_des_14, Unset):
            sls_misc_des_14 = UNSET
        else:
            sls_misc_des_14 = self.sls_misc_des_14

        sls_misc_des_15: None | str | Unset
        if isinstance(self.sls_misc_des_15, Unset):
            sls_misc_des_15 = UNSET
        else:
            sls_misc_des_15 = self.sls_misc_des_15

        sls_misc_des_16: None | str | Unset
        if isinstance(self.sls_misc_des_16, Unset):
            sls_misc_des_16 = UNSET
        else:
            sls_misc_des_16 = self.sls_misc_des_16

        sls_misc_des_17: None | str | Unset
        if isinstance(self.sls_misc_des_17, Unset):
            sls_misc_des_17 = UNSET
        else:
            sls_misc_des_17 = self.sls_misc_des_17

        sls_misc_des_18: None | str | Unset
        if isinstance(self.sls_misc_des_18, Unset):
            sls_misc_des_18 = UNSET
        else:
            sls_misc_des_18 = self.sls_misc_des_18

        sls_misc_des_19: None | str | Unset
        if isinstance(self.sls_misc_des_19, Unset):
            sls_misc_des_19 = UNSET
        else:
            sls_misc_des_19 = self.sls_misc_des_19

        sls_misc_des_20: None | str | Unset
        if isinstance(self.sls_misc_des_20, Unset):
            sls_misc_des_20 = UNSET
        else:
            sls_misc_des_20 = self.sls_misc_des_20

        sls_misc_des_21: None | str | Unset
        if isinstance(self.sls_misc_des_21, Unset):
            sls_misc_des_21 = UNSET
        else:
            sls_misc_des_21 = self.sls_misc_des_21

        sls_misc_des_22: None | str | Unset
        if isinstance(self.sls_misc_des_22, Unset):
            sls_misc_des_22 = UNSET
        else:
            sls_misc_des_22 = self.sls_misc_des_22

        sls_misc_des_23: None | str | Unset
        if isinstance(self.sls_misc_des_23, Unset):
            sls_misc_des_23 = UNSET
        else:
            sls_misc_des_23 = self.sls_misc_des_23

        sls_misc_des_24: None | str | Unset
        if isinstance(self.sls_misc_des_24, Unset):
            sls_misc_des_24 = UNSET
        else:
            sls_misc_des_24 = self.sls_misc_des_24

        sls_misc_des_25: None | str | Unset
        if isinstance(self.sls_misc_des_25, Unset):
            sls_misc_des_25 = UNSET
        else:
            sls_misc_des_25 = self.sls_misc_des_25

        sls_misc_des_26: None | str | Unset
        if isinstance(self.sls_misc_des_26, Unset):
            sls_misc_des_26 = UNSET
        else:
            sls_misc_des_26 = self.sls_misc_des_26

        sls_misc_des_27: None | str | Unset
        if isinstance(self.sls_misc_des_27, Unset):
            sls_misc_des_27 = UNSET
        else:
            sls_misc_des_27 = self.sls_misc_des_27

        sls_misc_des_28: None | str | Unset
        if isinstance(self.sls_misc_des_28, Unset):
            sls_misc_des_28 = UNSET
        else:
            sls_misc_des_28 = self.sls_misc_des_28

        sls_misc_des_29: None | str | Unset
        if isinstance(self.sls_misc_des_29, Unset):
            sls_misc_des_29 = UNSET
        else:
            sls_misc_des_29 = self.sls_misc_des_29

        sls_misc_des_30: None | str | Unset
        if isinstance(self.sls_misc_des_30, Unset):
            sls_misc_des_30 = UNSET
        else:
            sls_misc_des_30 = self.sls_misc_des_30

        sls_misc_des_31: None | str | Unset
        if isinstance(self.sls_misc_des_31, Unset):
            sls_misc_des_31 = UNSET
        else:
            sls_misc_des_31 = self.sls_misc_des_31

        sls_misc_des_32: None | str | Unset
        if isinstance(self.sls_misc_des_32, Unset):
            sls_misc_des_32 = UNSET
        else:
            sls_misc_des_32 = self.sls_misc_des_32

        sls_misc_des_33: None | str | Unset
        if isinstance(self.sls_misc_des_33, Unset):
            sls_misc_des_33 = UNSET
        else:
            sls_misc_des_33 = self.sls_misc_des_33

        sls_misc_des_34: None | str | Unset
        if isinstance(self.sls_misc_des_34, Unset):
            sls_misc_des_34 = UNSET
        else:
            sls_misc_des_34 = self.sls_misc_des_34

        sls_misc_des_35: None | str | Unset
        if isinstance(self.sls_misc_des_35, Unset):
            sls_misc_des_35 = UNSET
        else:
            sls_misc_des_35 = self.sls_misc_des_35

        sls_misc_des_36: None | str | Unset
        if isinstance(self.sls_misc_des_36, Unset):
            sls_misc_des_36 = UNSET
        else:
            sls_misc_des_36 = self.sls_misc_des_36

        sls_misc_des_37: None | str | Unset
        if isinstance(self.sls_misc_des_37, Unset):
            sls_misc_des_37 = UNSET
        else:
            sls_misc_des_37 = self.sls_misc_des_37

        sls_misc_des_38: None | str | Unset
        if isinstance(self.sls_misc_des_38, Unset):
            sls_misc_des_38 = UNSET
        else:
            sls_misc_des_38 = self.sls_misc_des_38

        sls_misc_des_39: None | str | Unset
        if isinstance(self.sls_misc_des_39, Unset):
            sls_misc_des_39 = UNSET
        else:
            sls_misc_des_39 = self.sls_misc_des_39

        sls_misc_des_40: None | str | Unset
        if isinstance(self.sls_misc_des_40, Unset):
            sls_misc_des_40 = UNSET
        else:
            sls_misc_des_40 = self.sls_misc_des_40

        country_code = self.country_code

        tax_des_1: None | str | Unset
        if isinstance(self.tax_des_1, Unset):
            tax_des_1 = UNSET
        else:
            tax_des_1 = self.tax_des_1

        tax_des_2: None | str | Unset
        if isinstance(self.tax_des_2, Unset):
            tax_des_2 = UNSET
        else:
            tax_des_2 = self.tax_des_2

        mls_misc_des_1: None | str | Unset
        if isinstance(self.mls_misc_des_1, Unset):
            mls_misc_des_1 = UNSET
        else:
            mls_misc_des_1 = self.mls_misc_des_1

        mls_misc_des_2: None | str | Unset
        if isinstance(self.mls_misc_des_2, Unset):
            mls_misc_des_2 = UNSET
        else:
            mls_misc_des_2 = self.mls_misc_des_2

        mls_misc_des_3: None | str | Unset
        if isinstance(self.mls_misc_des_3, Unset):
            mls_misc_des_3 = UNSET
        else:
            mls_misc_des_3 = self.mls_misc_des_3

        mls_misc_des_4: None | str | Unset
        if isinstance(self.mls_misc_des_4, Unset):
            mls_misc_des_4 = UNSET
        else:
            mls_misc_des_4 = self.mls_misc_des_4

        mls_misc_des_5: None | str | Unset
        if isinstance(self.mls_misc_des_5, Unset):
            mls_misc_des_5 = UNSET
        else:
            mls_misc_des_5 = self.mls_misc_des_5

        mls_misc_des_6: None | str | Unset
        if isinstance(self.mls_misc_des_6, Unset):
            mls_misc_des_6 = UNSET
        else:
            mls_misc_des_6 = self.mls_misc_des_6

        mls_misc_des_7: None | str | Unset
        if isinstance(self.mls_misc_des_7, Unset):
            mls_misc_des_7 = UNSET
        else:
            mls_misc_des_7 = self.mls_misc_des_7

        mls_misc_des_8: None | str | Unset
        if isinstance(self.mls_misc_des_8, Unset):
            mls_misc_des_8 = UNSET
        else:
            mls_misc_des_8 = self.mls_misc_des_8

        mls_misc_des_9: None | str | Unset
        if isinstance(self.mls_misc_des_9, Unset):
            mls_misc_des_9 = UNSET
        else:
            mls_misc_des_9 = self.mls_misc_des_9

        mls_misc_des_10: None | str | Unset
        if isinstance(self.mls_misc_des_10, Unset):
            mls_misc_des_10 = UNSET
        else:
            mls_misc_des_10 = self.mls_misc_des_10

        mls_misc_des_11: None | str | Unset
        if isinstance(self.mls_misc_des_11, Unset):
            mls_misc_des_11 = UNSET
        else:
            mls_misc_des_11 = self.mls_misc_des_11

        mls_misc_des_12: None | str | Unset
        if isinstance(self.mls_misc_des_12, Unset):
            mls_misc_des_12 = UNSET
        else:
            mls_misc_des_12 = self.mls_misc_des_12

        mls_misc_des_13: None | str | Unset
        if isinstance(self.mls_misc_des_13, Unset):
            mls_misc_des_13 = UNSET
        else:
            mls_misc_des_13 = self.mls_misc_des_13

        mls_misc_des_14: None | str | Unset
        if isinstance(self.mls_misc_des_14, Unset):
            mls_misc_des_14 = UNSET
        else:
            mls_misc_des_14 = self.mls_misc_des_14

        mls_misc_des_15: None | str | Unset
        if isinstance(self.mls_misc_des_15, Unset):
            mls_misc_des_15 = UNSET
        else:
            mls_misc_des_15 = self.mls_misc_des_15

        mls_misc_des_16: None | str | Unset
        if isinstance(self.mls_misc_des_16, Unset):
            mls_misc_des_16 = UNSET
        else:
            mls_misc_des_16 = self.mls_misc_des_16

        mls_misc_des_17: None | str | Unset
        if isinstance(self.mls_misc_des_17, Unset):
            mls_misc_des_17 = UNSET
        else:
            mls_misc_des_17 = self.mls_misc_des_17

        mls_misc_des_18: None | str | Unset
        if isinstance(self.mls_misc_des_18, Unset):
            mls_misc_des_18 = UNSET
        else:
            mls_misc_des_18 = self.mls_misc_des_18

        mls_misc_des_19: None | str | Unset
        if isinstance(self.mls_misc_des_19, Unset):
            mls_misc_des_19 = UNSET
        else:
            mls_misc_des_19 = self.mls_misc_des_19

        mls_misc_des_20: None | str | Unset
        if isinstance(self.mls_misc_des_20, Unset):
            mls_misc_des_20 = UNSET
        else:
            mls_misc_des_20 = self.mls_misc_des_20

        mls_vin_misc_des_1: None | str | Unset
        if isinstance(self.mls_vin_misc_des_1, Unset):
            mls_vin_misc_des_1 = UNSET
        else:
            mls_vin_misc_des_1 = self.mls_vin_misc_des_1

        mls_vin_misc_des_2: None | str | Unset
        if isinstance(self.mls_vin_misc_des_2, Unset):
            mls_vin_misc_des_2 = UNSET
        else:
            mls_vin_misc_des_2 = self.mls_vin_misc_des_2

        mls_vin_misc_des_3: None | str | Unset
        if isinstance(self.mls_vin_misc_des_3, Unset):
            mls_vin_misc_des_3 = UNSET
        else:
            mls_vin_misc_des_3 = self.mls_vin_misc_des_3

        mls_vin_misc_des_4: None | str | Unset
        if isinstance(self.mls_vin_misc_des_4, Unset):
            mls_vin_misc_des_4 = UNSET
        else:
            mls_vin_misc_des_4 = self.mls_vin_misc_des_4

        mls_vin_misc_des_5: None | str | Unset
        if isinstance(self.mls_vin_misc_des_5, Unset):
            mls_vin_misc_des_5 = UNSET
        else:
            mls_vin_misc_des_5 = self.mls_vin_misc_des_5

        mls_vin_misc_des_6: None | str | Unset
        if isinstance(self.mls_vin_misc_des_6, Unset):
            mls_vin_misc_des_6 = UNSET
        else:
            mls_vin_misc_des_6 = self.mls_vin_misc_des_6

        mls_vin_misc_des_7: None | str | Unset
        if isinstance(self.mls_vin_misc_des_7, Unset):
            mls_vin_misc_des_7 = UNSET
        else:
            mls_vin_misc_des_7 = self.mls_vin_misc_des_7

        mls_vin_misc_des_8: None | str | Unset
        if isinstance(self.mls_vin_misc_des_8, Unset):
            mls_vin_misc_des_8 = UNSET
        else:
            mls_vin_misc_des_8 = self.mls_vin_misc_des_8

        mls_vin_misc_des_9: None | str | Unset
        if isinstance(self.mls_vin_misc_des_9, Unset):
            mls_vin_misc_des_9 = UNSET
        else:
            mls_vin_misc_des_9 = self.mls_vin_misc_des_9

        mls_vin_misc_des_10: None | str | Unset
        if isinstance(self.mls_vin_misc_des_10, Unset):
            mls_vin_misc_des_10 = UNSET
        else:
            mls_vin_misc_des_10 = self.mls_vin_misc_des_10

        mls_vin_misc_des_11: None | str | Unset
        if isinstance(self.mls_vin_misc_des_11, Unset):
            mls_vin_misc_des_11 = UNSET
        else:
            mls_vin_misc_des_11 = self.mls_vin_misc_des_11

        mls_vin_misc_des_12: None | str | Unset
        if isinstance(self.mls_vin_misc_des_12, Unset):
            mls_vin_misc_des_12 = UNSET
        else:
            mls_vin_misc_des_12 = self.mls_vin_misc_des_12

        mls_vin_misc_des_13: None | str | Unset
        if isinstance(self.mls_vin_misc_des_13, Unset):
            mls_vin_misc_des_13 = UNSET
        else:
            mls_vin_misc_des_13 = self.mls_vin_misc_des_13

        mls_vin_misc_des_14: None | str | Unset
        if isinstance(self.mls_vin_misc_des_14, Unset):
            mls_vin_misc_des_14 = UNSET
        else:
            mls_vin_misc_des_14 = self.mls_vin_misc_des_14

        mls_vin_misc_des_15: None | str | Unset
        if isinstance(self.mls_vin_misc_des_15, Unset):
            mls_vin_misc_des_15 = UNSET
        else:
            mls_vin_misc_des_15 = self.mls_vin_misc_des_15

        mls_vin_misc_des_16: None | str | Unset
        if isinstance(self.mls_vin_misc_des_16, Unset):
            mls_vin_misc_des_16 = UNSET
        else:
            mls_vin_misc_des_16 = self.mls_vin_misc_des_16

        mls_vin_misc_des_17: None | str | Unset
        if isinstance(self.mls_vin_misc_des_17, Unset):
            mls_vin_misc_des_17 = UNSET
        else:
            mls_vin_misc_des_17 = self.mls_vin_misc_des_17

        mls_vin_misc_des_18: None | str | Unset
        if isinstance(self.mls_vin_misc_des_18, Unset):
            mls_vin_misc_des_18 = UNSET
        else:
            mls_vin_misc_des_18 = self.mls_vin_misc_des_18

        mls_vin_misc_des_19: None | str | Unset
        if isinstance(self.mls_vin_misc_des_19, Unset):
            mls_vin_misc_des_19 = UNSET
        else:
            mls_vin_misc_des_19 = self.mls_vin_misc_des_19

        mls_vin_misc_des_20: None | str | Unset
        if isinstance(self.mls_vin_misc_des_20, Unset):
            mls_vin_misc_des_20 = UNSET
        else:
            mls_vin_misc_des_20 = self.mls_vin_misc_des_20

        exchange_rate_pur = self.exchange_rate_pur

        exchange_rate_sls = self.exchange_rate_sls

        ast_id_auto = self.ast_id_auto

        ast_id_last = self.ast_id_last

        ast_misc_des_1: None | str | Unset
        if isinstance(self.ast_misc_des_1, Unset):
            ast_misc_des_1 = UNSET
        else:
            ast_misc_des_1 = self.ast_misc_des_1

        ast_misc_des_2: None | str | Unset
        if isinstance(self.ast_misc_des_2, Unset):
            ast_misc_des_2 = UNSET
        else:
            ast_misc_des_2 = self.ast_misc_des_2

        ast_misc_des_3: None | str | Unset
        if isinstance(self.ast_misc_des_3, Unset):
            ast_misc_des_3 = UNSET
        else:
            ast_misc_des_3 = self.ast_misc_des_3

        ast_misc_des_4: None | str | Unset
        if isinstance(self.ast_misc_des_4, Unset):
            ast_misc_des_4 = UNSET
        else:
            ast_misc_des_4 = self.ast_misc_des_4

        ast_misc_des_5: None | str | Unset
        if isinstance(self.ast_misc_des_5, Unset):
            ast_misc_des_5 = UNSET
        else:
            ast_misc_des_5 = self.ast_misc_des_5

        ast_misc_des_6: None | str | Unset
        if isinstance(self.ast_misc_des_6, Unset):
            ast_misc_des_6 = UNSET
        else:
            ast_misc_des_6 = self.ast_misc_des_6

        ast_misc_des_7: None | str | Unset
        if isinstance(self.ast_misc_des_7, Unset):
            ast_misc_des_7 = UNSET
        else:
            ast_misc_des_7 = self.ast_misc_des_7

        ast_misc_des_8: None | str | Unset
        if isinstance(self.ast_misc_des_8, Unset):
            ast_misc_des_8 = UNSET
        else:
            ast_misc_des_8 = self.ast_misc_des_8

        ast_misc_des_9: None | str | Unset
        if isinstance(self.ast_misc_des_9, Unset):
            ast_misc_des_9 = UNSET
        else:
            ast_misc_des_9 = self.ast_misc_des_9

        ast_misc_des_10: None | str | Unset
        if isinstance(self.ast_misc_des_10, Unset):
            ast_misc_des_10 = UNSET
        else:
            ast_misc_des_10 = self.ast_misc_des_10

        ast_misc_des_11: None | str | Unset
        if isinstance(self.ast_misc_des_11, Unset):
            ast_misc_des_11 = UNSET
        else:
            ast_misc_des_11 = self.ast_misc_des_11

        ast_misc_des_12: None | str | Unset
        if isinstance(self.ast_misc_des_12, Unset):
            ast_misc_des_12 = UNSET
        else:
            ast_misc_des_12 = self.ast_misc_des_12

        ast_misc_des_13: None | str | Unset
        if isinstance(self.ast_misc_des_13, Unset):
            ast_misc_des_13 = UNSET
        else:
            ast_misc_des_13 = self.ast_misc_des_13

        ast_misc_des_14: None | str | Unset
        if isinstance(self.ast_misc_des_14, Unset):
            ast_misc_des_14 = UNSET
        else:
            ast_misc_des_14 = self.ast_misc_des_14

        ast_misc_des_15: None | str | Unset
        if isinstance(self.ast_misc_des_15, Unset):
            ast_misc_des_15 = UNSET
        else:
            ast_misc_des_15 = self.ast_misc_des_15

        ast_misc_des_16: None | str | Unset
        if isinstance(self.ast_misc_des_16, Unset):
            ast_misc_des_16 = UNSET
        else:
            ast_misc_des_16 = self.ast_misc_des_16

        ast_misc_des_17: None | str | Unset
        if isinstance(self.ast_misc_des_17, Unset):
            ast_misc_des_17 = UNSET
        else:
            ast_misc_des_17 = self.ast_misc_des_17

        ast_misc_des_18: None | str | Unset
        if isinstance(self.ast_misc_des_18, Unset):
            ast_misc_des_18 = UNSET
        else:
            ast_misc_des_18 = self.ast_misc_des_18

        ast_misc_des_19: None | str | Unset
        if isinstance(self.ast_misc_des_19, Unset):
            ast_misc_des_19 = UNSET
        else:
            ast_misc_des_19 = self.ast_misc_des_19

        ast_misc_des_20: None | str | Unset
        if isinstance(self.ast_misc_des_20, Unset):
            ast_misc_des_20 = UNSET
        else:
            ast_misc_des_20 = self.ast_misc_des_20

        azure_ad_client_id: None | str | Unset
        if isinstance(self.azure_ad_client_id, Unset):
            azure_ad_client_id = UNSET
        else:
            azure_ad_client_id = self.azure_ad_client_id

        azure_ad_tenant_id: None | str | Unset
        if isinstance(self.azure_ad_tenant_id, Unset):
            azure_ad_tenant_id = UNSET
        else:
            azure_ad_tenant_id = self.azure_ad_tenant_id

        azure_ad_instance: None | str | Unset
        if isinstance(self.azure_ad_instance, Unset):
            azure_ad_instance = UNSET
        else:
            azure_ad_instance = self.azure_ad_instance

        precision_parts = self.precision_parts

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if serial_nbr is not UNSET:
            field_dict["SerialNbr"] = serial_nbr
        if generation_delimiter is not UNSET:
            field_dict["GenerationDelimiter"] = generation_delimiter
        if emp_id_auto is not UNSET:
            field_dict["EmpIdAuto"] = emp_id_auto
        if emp_id_last is not UNSET:
            field_dict["EmpIdLast"] = emp_id_last
        if emp_misc_des_1 is not UNSET:
            field_dict["EmpMiscDes1"] = emp_misc_des_1
        if emp_misc_des_2 is not UNSET:
            field_dict["EmpMiscDes2"] = emp_misc_des_2
        if emp_misc_des_3 is not UNSET:
            field_dict["EmpMiscDes3"] = emp_misc_des_3
        if emp_misc_des_4 is not UNSET:
            field_dict["EmpMiscDes4"] = emp_misc_des_4
        if emp_misc_des_5 is not UNSET:
            field_dict["EmpMiscDes5"] = emp_misc_des_5
        if cus_id_auto is not UNSET:
            field_dict["CusIdAuto"] = cus_id_auto
        if cus_id_last is not UNSET:
            field_dict["CusIdLast"] = cus_id_last
        if cus_misc_des_1 is not UNSET:
            field_dict["CusMiscDes1"] = cus_misc_des_1
        if cus_misc_des_2 is not UNSET:
            field_dict["CusMiscDes2"] = cus_misc_des_2
        if cus_misc_des_3 is not UNSET:
            field_dict["CusMiscDes3"] = cus_misc_des_3
        if cus_misc_des_4 is not UNSET:
            field_dict["CusMiscDes4"] = cus_misc_des_4
        if cus_misc_des_5 is not UNSET:
            field_dict["CusMiscDes5"] = cus_misc_des_5
        if cus_misc_des_6 is not UNSET:
            field_dict["CusMiscDes6"] = cus_misc_des_6
        if cus_misc_des_7 is not UNSET:
            field_dict["CusMiscDes7"] = cus_misc_des_7
        if cus_misc_des_8 is not UNSET:
            field_dict["CusMiscDes8"] = cus_misc_des_8
        if cus_misc_des_9 is not UNSET:
            field_dict["CusMiscDes9"] = cus_misc_des_9
        if cus_misc_des_10 is not UNSET:
            field_dict["CusMiscDes10"] = cus_misc_des_10
        if cus_misc_des_11 is not UNSET:
            field_dict["CusMiscDes11"] = cus_misc_des_11
        if cus_misc_des_12 is not UNSET:
            field_dict["CusMiscDes12"] = cus_misc_des_12
        if cus_misc_des_13 is not UNSET:
            field_dict["CusMiscDes13"] = cus_misc_des_13
        if cus_misc_des_14 is not UNSET:
            field_dict["CusMiscDes14"] = cus_misc_des_14
        if cus_misc_des_15 is not UNSET:
            field_dict["CusMiscDes15"] = cus_misc_des_15
        if cus_misc_des_16 is not UNSET:
            field_dict["CusMiscDes16"] = cus_misc_des_16
        if cus_misc_des_17 is not UNSET:
            field_dict["CusMiscDes17"] = cus_misc_des_17
        if cus_misc_des_18 is not UNSET:
            field_dict["CusMiscDes18"] = cus_misc_des_18
        if cus_misc_des_19 is not UNSET:
            field_dict["CusMiscDes19"] = cus_misc_des_19
        if cus_misc_des_20 is not UNSET:
            field_dict["CusMiscDes20"] = cus_misc_des_20
        if ven_id_auto is not UNSET:
            field_dict["VenIdAuto"] = ven_id_auto
        if ven_id_last is not UNSET:
            field_dict["VenIdLast"] = ven_id_last
        if ven_misc_des_1 is not UNSET:
            field_dict["VenMiscDes1"] = ven_misc_des_1
        if ven_misc_des_2 is not UNSET:
            field_dict["VenMiscDes2"] = ven_misc_des_2
        if ven_misc_des_3 is not UNSET:
            field_dict["VenMiscDes3"] = ven_misc_des_3
        if ven_misc_des_4 is not UNSET:
            field_dict["VenMiscDes4"] = ven_misc_des_4
        if ven_misc_des_5 is not UNSET:
            field_dict["VenMiscDes5"] = ven_misc_des_5
        if prt_misc_des_1 is not UNSET:
            field_dict["PrtMiscDes1"] = prt_misc_des_1
        if prt_misc_des_2 is not UNSET:
            field_dict["PrtMiscDes2"] = prt_misc_des_2
        if prt_misc_des_3 is not UNSET:
            field_dict["PrtMiscDes3"] = prt_misc_des_3
        if prt_misc_des_4 is not UNSET:
            field_dict["PrtMiscDes4"] = prt_misc_des_4
        if prt_misc_des_5 is not UNSET:
            field_dict["PrtMiscDes5"] = prt_misc_des_5
        if prt_misc_des_6 is not UNSET:
            field_dict["PrtMiscDes6"] = prt_misc_des_6
        if prt_misc_des_7 is not UNSET:
            field_dict["PrtMiscDes7"] = prt_misc_des_7
        if prt_misc_des_8 is not UNSET:
            field_dict["PrtMiscDes8"] = prt_misc_des_8
        if prt_misc_des_9 is not UNSET:
            field_dict["PrtMiscDes9"] = prt_misc_des_9
        if prt_misc_des_10 is not UNSET:
            field_dict["PrtMiscDes10"] = prt_misc_des_10
        if prt_misc_des_11 is not UNSET:
            field_dict["PrtMiscDes11"] = prt_misc_des_11
        if prt_misc_des_12 is not UNSET:
            field_dict["PrtMiscDes12"] = prt_misc_des_12
        if prt_misc_des_13 is not UNSET:
            field_dict["PrtMiscDes13"] = prt_misc_des_13
        if prt_misc_des_14 is not UNSET:
            field_dict["PrtMiscDes14"] = prt_misc_des_14
        if prt_misc_des_15 is not UNSET:
            field_dict["PrtMiscDes15"] = prt_misc_des_15
        if prt_misc_des_16 is not UNSET:
            field_dict["PrtMiscDes16"] = prt_misc_des_16
        if prt_misc_des_17 is not UNSET:
            field_dict["PrtMiscDes17"] = prt_misc_des_17
        if prt_misc_des_18 is not UNSET:
            field_dict["PrtMiscDes18"] = prt_misc_des_18
        if prt_misc_des_19 is not UNSET:
            field_dict["PrtMiscDes19"] = prt_misc_des_19
        if prt_misc_des_20 is not UNSET:
            field_dict["PrtMiscDes20"] = prt_misc_des_20
        if mca_misc_des_1 is not UNSET:
            field_dict["McaMiscDes1"] = mca_misc_des_1
        if mca_misc_des_2 is not UNSET:
            field_dict["McaMiscDes2"] = mca_misc_des_2
        if mca_misc_des_3 is not UNSET:
            field_dict["McaMiscDes3"] = mca_misc_des_3
        if mca_misc_des_4 is not UNSET:
            field_dict["McaMiscDes4"] = mca_misc_des_4
        if mca_misc_des_5 is not UNSET:
            field_dict["McaMiscDes5"] = mca_misc_des_5
        if lbr_misc_des_1 is not UNSET:
            field_dict["LbrMiscDes1"] = lbr_misc_des_1
        if lbr_misc_des_2 is not UNSET:
            field_dict["LbrMiscDes2"] = lbr_misc_des_2
        if lbr_misc_des_3 is not UNSET:
            field_dict["LbrMiscDes3"] = lbr_misc_des_3
        if lbr_misc_des_4 is not UNSET:
            field_dict["LbrMiscDes4"] = lbr_misc_des_4
        if lbr_misc_des_5 is not UNSET:
            field_dict["LbrMiscDes5"] = lbr_misc_des_5
        if corp_misc_des_1 is not UNSET:
            field_dict["CorpMiscDes1"] = corp_misc_des_1
        if corp_misc_des_2 is not UNSET:
            field_dict["CorpMiscDes2"] = corp_misc_des_2
        if corp_misc_des_3 is not UNSET:
            field_dict["CorpMiscDes3"] = corp_misc_des_3
        if corp_misc_des_4 is not UNSET:
            field_dict["CorpMiscDes4"] = corp_misc_des_4
        if corp_misc_des_5 is not UNSET:
            field_dict["CorpMiscDes5"] = corp_misc_des_5
        if corp_misc_des_6 is not UNSET:
            field_dict["CorpMiscDes6"] = corp_misc_des_6
        if corp_misc_des_7 is not UNSET:
            field_dict["CorpMiscDes7"] = corp_misc_des_7
        if corp_misc_des_8 is not UNSET:
            field_dict["CorpMiscDes8"] = corp_misc_des_8
        if corp_misc_des_9 is not UNSET:
            field_dict["CorpMiscDes9"] = corp_misc_des_9
        if corp_misc_des_10 is not UNSET:
            field_dict["CorpMiscDes10"] = corp_misc_des_10
        if corp_misc_des_11 is not UNSET:
            field_dict["CorpMiscDes11"] = corp_misc_des_11
        if corp_misc_des_12 is not UNSET:
            field_dict["CorpMiscDes12"] = corp_misc_des_12
        if corp_misc_des_13 is not UNSET:
            field_dict["CorpMiscDes13"] = corp_misc_des_13
        if corp_misc_des_14 is not UNSET:
            field_dict["CorpMiscDes14"] = corp_misc_des_14
        if corp_misc_des_15 is not UNSET:
            field_dict["CorpMiscDes15"] = corp_misc_des_15
        if corp_misc_des_16 is not UNSET:
            field_dict["CorpMiscDes16"] = corp_misc_des_16
        if corp_misc_des_17 is not UNSET:
            field_dict["CorpMiscDes17"] = corp_misc_des_17
        if corp_misc_des_18 is not UNSET:
            field_dict["CorpMiscDes18"] = corp_misc_des_18
        if corp_misc_des_19 is not UNSET:
            field_dict["CorpMiscDes19"] = corp_misc_des_19
        if corp_misc_des_20 is not UNSET:
            field_dict["CorpMiscDes20"] = corp_misc_des_20
        if brn_misc_des_1 is not UNSET:
            field_dict["BrnMiscDes1"] = brn_misc_des_1
        if brn_misc_des_2 is not UNSET:
            field_dict["BrnMiscDes2"] = brn_misc_des_2
        if brn_misc_des_3 is not UNSET:
            field_dict["BrnMiscDes3"] = brn_misc_des_3
        if brn_misc_des_4 is not UNSET:
            field_dict["BrnMiscDes4"] = brn_misc_des_4
        if brn_misc_des_5 is not UNSET:
            field_dict["BrnMiscDes5"] = brn_misc_des_5
        if brn_misc_des_6 is not UNSET:
            field_dict["BrnMiscDes6"] = brn_misc_des_6
        if brn_misc_des_7 is not UNSET:
            field_dict["BrnMiscDes7"] = brn_misc_des_7
        if brn_misc_des_8 is not UNSET:
            field_dict["BrnMiscDes8"] = brn_misc_des_8
        if brn_misc_des_9 is not UNSET:
            field_dict["BrnMiscDes9"] = brn_misc_des_9
        if brn_misc_des_10 is not UNSET:
            field_dict["BrnMiscDes10"] = brn_misc_des_10
        if brn_misc_des_11 is not UNSET:
            field_dict["BrnMiscDes11"] = brn_misc_des_11
        if brn_misc_des_12 is not UNSET:
            field_dict["BrnMiscDes12"] = brn_misc_des_12
        if brn_misc_des_13 is not UNSET:
            field_dict["BrnMiscDes13"] = brn_misc_des_13
        if brn_misc_des_14 is not UNSET:
            field_dict["BrnMiscDes14"] = brn_misc_des_14
        if brn_misc_des_15 is not UNSET:
            field_dict["BrnMiscDes15"] = brn_misc_des_15
        if brn_misc_des_16 is not UNSET:
            field_dict["BrnMiscDes16"] = brn_misc_des_16
        if brn_misc_des_17 is not UNSET:
            field_dict["BrnMiscDes17"] = brn_misc_des_17
        if brn_misc_des_18 is not UNSET:
            field_dict["BrnMiscDes18"] = brn_misc_des_18
        if brn_misc_des_19 is not UNSET:
            field_dict["BrnMiscDes19"] = brn_misc_des_19
        if brn_misc_des_20 is not UNSET:
            field_dict["BrnMiscDes20"] = brn_misc_des_20
        if unt_id_auto is not UNSET:
            field_dict["UntIdAuto"] = unt_id_auto
        if unt_id_last is not UNSET:
            field_dict["UntIdLast"] = unt_id_last
        if unt_misc_des_1 is not UNSET:
            field_dict["UntMiscDes1"] = unt_misc_des_1
        if unt_misc_des_2 is not UNSET:
            field_dict["UntMiscDes2"] = unt_misc_des_2
        if unt_misc_des_3 is not UNSET:
            field_dict["UntMiscDes3"] = unt_misc_des_3
        if unt_misc_des_4 is not UNSET:
            field_dict["UntMiscDes4"] = unt_misc_des_4
        if unt_misc_des_5 is not UNSET:
            field_dict["UntMiscDes5"] = unt_misc_des_5
        if unt_misc_des_6 is not UNSET:
            field_dict["UntMiscDes6"] = unt_misc_des_6
        if unt_misc_des_7 is not UNSET:
            field_dict["UntMiscDes7"] = unt_misc_des_7
        if unt_misc_des_8 is not UNSET:
            field_dict["UntMiscDes8"] = unt_misc_des_8
        if unt_misc_des_9 is not UNSET:
            field_dict["UntMiscDes9"] = unt_misc_des_9
        if unt_misc_des_10 is not UNSET:
            field_dict["UntMiscDes10"] = unt_misc_des_10
        if unt_misc_des_11 is not UNSET:
            field_dict["UntMiscDes11"] = unt_misc_des_11
        if unt_misc_des_12 is not UNSET:
            field_dict["UntMiscDes12"] = unt_misc_des_12
        if unt_misc_des_13 is not UNSET:
            field_dict["UntMiscDes13"] = unt_misc_des_13
        if unt_misc_des_14 is not UNSET:
            field_dict["UntMiscDes14"] = unt_misc_des_14
        if unt_misc_des_15 is not UNSET:
            field_dict["UntMiscDes15"] = unt_misc_des_15
        if unt_misc_des_16 is not UNSET:
            field_dict["UntMiscDes16"] = unt_misc_des_16
        if unt_misc_des_17 is not UNSET:
            field_dict["UntMiscDes17"] = unt_misc_des_17
        if unt_misc_des_18 is not UNSET:
            field_dict["UntMiscDes18"] = unt_misc_des_18
        if unt_misc_des_19 is not UNSET:
            field_dict["UntMiscDes19"] = unt_misc_des_19
        if unt_misc_des_20 is not UNSET:
            field_dict["UntMiscDes20"] = unt_misc_des_20
        if unt_misc_des_21 is not UNSET:
            field_dict["UntMiscDes21"] = unt_misc_des_21
        if unt_misc_des_22 is not UNSET:
            field_dict["UntMiscDes22"] = unt_misc_des_22
        if unt_misc_des_23 is not UNSET:
            field_dict["UntMiscDes23"] = unt_misc_des_23
        if unt_misc_des_24 is not UNSET:
            field_dict["UntMiscDes24"] = unt_misc_des_24
        if unt_misc_des_25 is not UNSET:
            field_dict["UntMiscDes25"] = unt_misc_des_25
        if unt_misc_des_26 is not UNSET:
            field_dict["UntMiscDes26"] = unt_misc_des_26
        if unt_misc_des_27 is not UNSET:
            field_dict["UntMiscDes27"] = unt_misc_des_27
        if unt_misc_des_28 is not UNSET:
            field_dict["UntMiscDes28"] = unt_misc_des_28
        if unt_misc_des_29 is not UNSET:
            field_dict["UntMiscDes29"] = unt_misc_des_29
        if unt_misc_des_30 is not UNSET:
            field_dict["UntMiscDes30"] = unt_misc_des_30
        if unt_misc_des_31 is not UNSET:
            field_dict["UntMiscDes31"] = unt_misc_des_31
        if unt_misc_des_32 is not UNSET:
            field_dict["UntMiscDes32"] = unt_misc_des_32
        if unt_misc_des_33 is not UNSET:
            field_dict["UntMiscDes33"] = unt_misc_des_33
        if unt_misc_des_34 is not UNSET:
            field_dict["UntMiscDes34"] = unt_misc_des_34
        if unt_misc_des_35 is not UNSET:
            field_dict["UntMiscDes35"] = unt_misc_des_35
        if unt_misc_des_36 is not UNSET:
            field_dict["UntMiscDes36"] = unt_misc_des_36
        if unt_misc_des_37 is not UNSET:
            field_dict["UntMiscDes37"] = unt_misc_des_37
        if unt_misc_des_38 is not UNSET:
            field_dict["UntMiscDes38"] = unt_misc_des_38
        if unt_misc_des_39 is not UNSET:
            field_dict["UntMiscDes39"] = unt_misc_des_39
        if unt_misc_des_40 is not UNSET:
            field_dict["UntMiscDes40"] = unt_misc_des_40
        if sls_misc_des_1 is not UNSET:
            field_dict["SlsMiscDes1"] = sls_misc_des_1
        if sls_misc_des_2 is not UNSET:
            field_dict["SlsMiscDes2"] = sls_misc_des_2
        if sls_misc_des_3 is not UNSET:
            field_dict["SlsMiscDes3"] = sls_misc_des_3
        if sls_misc_des_4 is not UNSET:
            field_dict["SlsMiscDes4"] = sls_misc_des_4
        if sls_misc_des_5 is not UNSET:
            field_dict["SlsMiscDes5"] = sls_misc_des_5
        if sls_misc_des_6 is not UNSET:
            field_dict["SlsMiscDes6"] = sls_misc_des_6
        if sls_misc_des_7 is not UNSET:
            field_dict["SlsMiscDes7"] = sls_misc_des_7
        if sls_misc_des_8 is not UNSET:
            field_dict["SlsMiscDes8"] = sls_misc_des_8
        if sls_misc_des_9 is not UNSET:
            field_dict["SlsMiscDes9"] = sls_misc_des_9
        if sls_misc_des_10 is not UNSET:
            field_dict["SlsMiscDes10"] = sls_misc_des_10
        if sls_misc_des_11 is not UNSET:
            field_dict["SlsMiscDes11"] = sls_misc_des_11
        if sls_misc_des_12 is not UNSET:
            field_dict["SlsMiscDes12"] = sls_misc_des_12
        if sls_misc_des_13 is not UNSET:
            field_dict["SlsMiscDes13"] = sls_misc_des_13
        if sls_misc_des_14 is not UNSET:
            field_dict["SlsMiscDes14"] = sls_misc_des_14
        if sls_misc_des_15 is not UNSET:
            field_dict["SlsMiscDes15"] = sls_misc_des_15
        if sls_misc_des_16 is not UNSET:
            field_dict["SlsMiscDes16"] = sls_misc_des_16
        if sls_misc_des_17 is not UNSET:
            field_dict["SlsMiscDes17"] = sls_misc_des_17
        if sls_misc_des_18 is not UNSET:
            field_dict["SlsMiscDes18"] = sls_misc_des_18
        if sls_misc_des_19 is not UNSET:
            field_dict["SlsMiscDes19"] = sls_misc_des_19
        if sls_misc_des_20 is not UNSET:
            field_dict["SlsMiscDes20"] = sls_misc_des_20
        if sls_misc_des_21 is not UNSET:
            field_dict["SlsMiscDes21"] = sls_misc_des_21
        if sls_misc_des_22 is not UNSET:
            field_dict["SlsMiscDes22"] = sls_misc_des_22
        if sls_misc_des_23 is not UNSET:
            field_dict["SlsMiscDes23"] = sls_misc_des_23
        if sls_misc_des_24 is not UNSET:
            field_dict["SlsMiscDes24"] = sls_misc_des_24
        if sls_misc_des_25 is not UNSET:
            field_dict["SlsMiscDes25"] = sls_misc_des_25
        if sls_misc_des_26 is not UNSET:
            field_dict["SlsMiscDes26"] = sls_misc_des_26
        if sls_misc_des_27 is not UNSET:
            field_dict["SlsMiscDes27"] = sls_misc_des_27
        if sls_misc_des_28 is not UNSET:
            field_dict["SlsMiscDes28"] = sls_misc_des_28
        if sls_misc_des_29 is not UNSET:
            field_dict["SlsMiscDes29"] = sls_misc_des_29
        if sls_misc_des_30 is not UNSET:
            field_dict["SlsMiscDes30"] = sls_misc_des_30
        if sls_misc_des_31 is not UNSET:
            field_dict["SlsMiscDes31"] = sls_misc_des_31
        if sls_misc_des_32 is not UNSET:
            field_dict["SlsMiscDes32"] = sls_misc_des_32
        if sls_misc_des_33 is not UNSET:
            field_dict["SlsMiscDes33"] = sls_misc_des_33
        if sls_misc_des_34 is not UNSET:
            field_dict["SlsMiscDes34"] = sls_misc_des_34
        if sls_misc_des_35 is not UNSET:
            field_dict["SlsMiscDes35"] = sls_misc_des_35
        if sls_misc_des_36 is not UNSET:
            field_dict["SlsMiscDes36"] = sls_misc_des_36
        if sls_misc_des_37 is not UNSET:
            field_dict["SlsMiscDes37"] = sls_misc_des_37
        if sls_misc_des_38 is not UNSET:
            field_dict["SlsMiscDes38"] = sls_misc_des_38
        if sls_misc_des_39 is not UNSET:
            field_dict["SlsMiscDes39"] = sls_misc_des_39
        if sls_misc_des_40 is not UNSET:
            field_dict["SlsMiscDes40"] = sls_misc_des_40
        if country_code is not UNSET:
            field_dict["CountryCode"] = country_code
        if tax_des_1 is not UNSET:
            field_dict["TaxDes1"] = tax_des_1
        if tax_des_2 is not UNSET:
            field_dict["TaxDes2"] = tax_des_2
        if mls_misc_des_1 is not UNSET:
            field_dict["MlsMiscDes1"] = mls_misc_des_1
        if mls_misc_des_2 is not UNSET:
            field_dict["MlsMiscDes2"] = mls_misc_des_2
        if mls_misc_des_3 is not UNSET:
            field_dict["MlsMiscDes3"] = mls_misc_des_3
        if mls_misc_des_4 is not UNSET:
            field_dict["MlsMiscDes4"] = mls_misc_des_4
        if mls_misc_des_5 is not UNSET:
            field_dict["MlsMiscDes5"] = mls_misc_des_5
        if mls_misc_des_6 is not UNSET:
            field_dict["MlsMiscDes6"] = mls_misc_des_6
        if mls_misc_des_7 is not UNSET:
            field_dict["MlsMiscDes7"] = mls_misc_des_7
        if mls_misc_des_8 is not UNSET:
            field_dict["MlsMiscDes8"] = mls_misc_des_8
        if mls_misc_des_9 is not UNSET:
            field_dict["MlsMiscDes9"] = mls_misc_des_9
        if mls_misc_des_10 is not UNSET:
            field_dict["MlsMiscDes10"] = mls_misc_des_10
        if mls_misc_des_11 is not UNSET:
            field_dict["MlsMiscDes11"] = mls_misc_des_11
        if mls_misc_des_12 is not UNSET:
            field_dict["MlsMiscDes12"] = mls_misc_des_12
        if mls_misc_des_13 is not UNSET:
            field_dict["MlsMiscDes13"] = mls_misc_des_13
        if mls_misc_des_14 is not UNSET:
            field_dict["MlsMiscDes14"] = mls_misc_des_14
        if mls_misc_des_15 is not UNSET:
            field_dict["MlsMiscDes15"] = mls_misc_des_15
        if mls_misc_des_16 is not UNSET:
            field_dict["MlsMiscDes16"] = mls_misc_des_16
        if mls_misc_des_17 is not UNSET:
            field_dict["MlsMiscDes17"] = mls_misc_des_17
        if mls_misc_des_18 is not UNSET:
            field_dict["MlsMiscDes18"] = mls_misc_des_18
        if mls_misc_des_19 is not UNSET:
            field_dict["MlsMiscDes19"] = mls_misc_des_19
        if mls_misc_des_20 is not UNSET:
            field_dict["MlsMiscDes20"] = mls_misc_des_20
        if mls_vin_misc_des_1 is not UNSET:
            field_dict["MlsVinMiscDes1"] = mls_vin_misc_des_1
        if mls_vin_misc_des_2 is not UNSET:
            field_dict["MlsVinMiscDes2"] = mls_vin_misc_des_2
        if mls_vin_misc_des_3 is not UNSET:
            field_dict["MlsVinMiscDes3"] = mls_vin_misc_des_3
        if mls_vin_misc_des_4 is not UNSET:
            field_dict["MlsVinMiscDes4"] = mls_vin_misc_des_4
        if mls_vin_misc_des_5 is not UNSET:
            field_dict["MlsVinMiscDes5"] = mls_vin_misc_des_5
        if mls_vin_misc_des_6 is not UNSET:
            field_dict["MlsVinMiscDes6"] = mls_vin_misc_des_6
        if mls_vin_misc_des_7 is not UNSET:
            field_dict["MlsVinMiscDes7"] = mls_vin_misc_des_7
        if mls_vin_misc_des_8 is not UNSET:
            field_dict["MlsVinMiscDes8"] = mls_vin_misc_des_8
        if mls_vin_misc_des_9 is not UNSET:
            field_dict["MlsVinMiscDes9"] = mls_vin_misc_des_9
        if mls_vin_misc_des_10 is not UNSET:
            field_dict["MlsVinMiscDes10"] = mls_vin_misc_des_10
        if mls_vin_misc_des_11 is not UNSET:
            field_dict["MlsVinMiscDes11"] = mls_vin_misc_des_11
        if mls_vin_misc_des_12 is not UNSET:
            field_dict["MlsVinMiscDes12"] = mls_vin_misc_des_12
        if mls_vin_misc_des_13 is not UNSET:
            field_dict["MlsVinMiscDes13"] = mls_vin_misc_des_13
        if mls_vin_misc_des_14 is not UNSET:
            field_dict["MlsVinMiscDes14"] = mls_vin_misc_des_14
        if mls_vin_misc_des_15 is not UNSET:
            field_dict["MlsVinMiscDes15"] = mls_vin_misc_des_15
        if mls_vin_misc_des_16 is not UNSET:
            field_dict["MlsVinMiscDes16"] = mls_vin_misc_des_16
        if mls_vin_misc_des_17 is not UNSET:
            field_dict["MlsVinMiscDes17"] = mls_vin_misc_des_17
        if mls_vin_misc_des_18 is not UNSET:
            field_dict["MlsVinMiscDes18"] = mls_vin_misc_des_18
        if mls_vin_misc_des_19 is not UNSET:
            field_dict["MlsVinMiscDes19"] = mls_vin_misc_des_19
        if mls_vin_misc_des_20 is not UNSET:
            field_dict["MlsVinMiscDes20"] = mls_vin_misc_des_20
        if exchange_rate_pur is not UNSET:
            field_dict["ExchangeRatePur"] = exchange_rate_pur
        if exchange_rate_sls is not UNSET:
            field_dict["ExchangeRateSls"] = exchange_rate_sls
        if ast_id_auto is not UNSET:
            field_dict["AstIdAuto"] = ast_id_auto
        if ast_id_last is not UNSET:
            field_dict["AstIdLast"] = ast_id_last
        if ast_misc_des_1 is not UNSET:
            field_dict["AstMiscDes1"] = ast_misc_des_1
        if ast_misc_des_2 is not UNSET:
            field_dict["AstMiscDes2"] = ast_misc_des_2
        if ast_misc_des_3 is not UNSET:
            field_dict["AstMiscDes3"] = ast_misc_des_3
        if ast_misc_des_4 is not UNSET:
            field_dict["AstMiscDes4"] = ast_misc_des_4
        if ast_misc_des_5 is not UNSET:
            field_dict["AstMiscDes5"] = ast_misc_des_5
        if ast_misc_des_6 is not UNSET:
            field_dict["AstMiscDes6"] = ast_misc_des_6
        if ast_misc_des_7 is not UNSET:
            field_dict["AstMiscDes7"] = ast_misc_des_7
        if ast_misc_des_8 is not UNSET:
            field_dict["AstMiscDes8"] = ast_misc_des_8
        if ast_misc_des_9 is not UNSET:
            field_dict["AstMiscDes9"] = ast_misc_des_9
        if ast_misc_des_10 is not UNSET:
            field_dict["AstMiscDes10"] = ast_misc_des_10
        if ast_misc_des_11 is not UNSET:
            field_dict["AstMiscDes11"] = ast_misc_des_11
        if ast_misc_des_12 is not UNSET:
            field_dict["AstMiscDes12"] = ast_misc_des_12
        if ast_misc_des_13 is not UNSET:
            field_dict["AstMiscDes13"] = ast_misc_des_13
        if ast_misc_des_14 is not UNSET:
            field_dict["AstMiscDes14"] = ast_misc_des_14
        if ast_misc_des_15 is not UNSET:
            field_dict["AstMiscDes15"] = ast_misc_des_15
        if ast_misc_des_16 is not UNSET:
            field_dict["AstMiscDes16"] = ast_misc_des_16
        if ast_misc_des_17 is not UNSET:
            field_dict["AstMiscDes17"] = ast_misc_des_17
        if ast_misc_des_18 is not UNSET:
            field_dict["AstMiscDes18"] = ast_misc_des_18
        if ast_misc_des_19 is not UNSET:
            field_dict["AstMiscDes19"] = ast_misc_des_19
        if ast_misc_des_20 is not UNSET:
            field_dict["AstMiscDes20"] = ast_misc_des_20
        if azure_ad_client_id is not UNSET:
            field_dict["AzureADClientID"] = azure_ad_client_id
        if azure_ad_tenant_id is not UNSET:
            field_dict["AzureADTenantID"] = azure_ad_tenant_id
        if azure_ad_instance is not UNSET:
            field_dict["AzureADInstance"] = azure_ad_instance
        if precision_parts is not UNSET:
            field_dict["PrecisionParts"] = precision_parts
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

        def _parse_serial_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        serial_nbr = _parse_serial_nbr(d.pop("SerialNbr", UNSET))

        def _parse_generation_delimiter(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        generation_delimiter = _parse_generation_delimiter(d.pop("GenerationDelimiter", UNSET))

        emp_id_auto = d.pop("EmpIdAuto", UNSET)

        emp_id_last = d.pop("EmpIdLast", UNSET)

        def _parse_emp_misc_des_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_misc_des_1 = _parse_emp_misc_des_1(d.pop("EmpMiscDes1", UNSET))

        def _parse_emp_misc_des_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_misc_des_2 = _parse_emp_misc_des_2(d.pop("EmpMiscDes2", UNSET))

        def _parse_emp_misc_des_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_misc_des_3 = _parse_emp_misc_des_3(d.pop("EmpMiscDes3", UNSET))

        def _parse_emp_misc_des_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_misc_des_4 = _parse_emp_misc_des_4(d.pop("EmpMiscDes4", UNSET))

        def _parse_emp_misc_des_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_misc_des_5 = _parse_emp_misc_des_5(d.pop("EmpMiscDes5", UNSET))

        cus_id_auto = d.pop("CusIdAuto", UNSET)

        cus_id_last = d.pop("CusIdLast", UNSET)

        def _parse_cus_misc_des_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_des_1 = _parse_cus_misc_des_1(d.pop("CusMiscDes1", UNSET))

        def _parse_cus_misc_des_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_des_2 = _parse_cus_misc_des_2(d.pop("CusMiscDes2", UNSET))

        def _parse_cus_misc_des_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_des_3 = _parse_cus_misc_des_3(d.pop("CusMiscDes3", UNSET))

        def _parse_cus_misc_des_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_des_4 = _parse_cus_misc_des_4(d.pop("CusMiscDes4", UNSET))

        def _parse_cus_misc_des_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_des_5 = _parse_cus_misc_des_5(d.pop("CusMiscDes5", UNSET))

        def _parse_cus_misc_des_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_des_6 = _parse_cus_misc_des_6(d.pop("CusMiscDes6", UNSET))

        def _parse_cus_misc_des_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_des_7 = _parse_cus_misc_des_7(d.pop("CusMiscDes7", UNSET))

        def _parse_cus_misc_des_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_des_8 = _parse_cus_misc_des_8(d.pop("CusMiscDes8", UNSET))

        def _parse_cus_misc_des_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_des_9 = _parse_cus_misc_des_9(d.pop("CusMiscDes9", UNSET))

        def _parse_cus_misc_des_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_des_10 = _parse_cus_misc_des_10(d.pop("CusMiscDes10", UNSET))

        def _parse_cus_misc_des_11(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_des_11 = _parse_cus_misc_des_11(d.pop("CusMiscDes11", UNSET))

        def _parse_cus_misc_des_12(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_des_12 = _parse_cus_misc_des_12(d.pop("CusMiscDes12", UNSET))

        def _parse_cus_misc_des_13(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_des_13 = _parse_cus_misc_des_13(d.pop("CusMiscDes13", UNSET))

        def _parse_cus_misc_des_14(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_des_14 = _parse_cus_misc_des_14(d.pop("CusMiscDes14", UNSET))

        def _parse_cus_misc_des_15(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_des_15 = _parse_cus_misc_des_15(d.pop("CusMiscDes15", UNSET))

        def _parse_cus_misc_des_16(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_des_16 = _parse_cus_misc_des_16(d.pop("CusMiscDes16", UNSET))

        def _parse_cus_misc_des_17(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_des_17 = _parse_cus_misc_des_17(d.pop("CusMiscDes17", UNSET))

        def _parse_cus_misc_des_18(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_des_18 = _parse_cus_misc_des_18(d.pop("CusMiscDes18", UNSET))

        def _parse_cus_misc_des_19(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_des_19 = _parse_cus_misc_des_19(d.pop("CusMiscDes19", UNSET))

        def _parse_cus_misc_des_20(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_des_20 = _parse_cus_misc_des_20(d.pop("CusMiscDes20", UNSET))

        ven_id_auto = d.pop("VenIdAuto", UNSET)

        ven_id_last = d.pop("VenIdLast", UNSET)

        def _parse_ven_misc_des_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_misc_des_1 = _parse_ven_misc_des_1(d.pop("VenMiscDes1", UNSET))

        def _parse_ven_misc_des_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_misc_des_2 = _parse_ven_misc_des_2(d.pop("VenMiscDes2", UNSET))

        def _parse_ven_misc_des_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_misc_des_3 = _parse_ven_misc_des_3(d.pop("VenMiscDes3", UNSET))

        def _parse_ven_misc_des_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_misc_des_4 = _parse_ven_misc_des_4(d.pop("VenMiscDes4", UNSET))

        def _parse_ven_misc_des_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_misc_des_5 = _parse_ven_misc_des_5(d.pop("VenMiscDes5", UNSET))

        def _parse_prt_misc_des_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_des_1 = _parse_prt_misc_des_1(d.pop("PrtMiscDes1", UNSET))

        def _parse_prt_misc_des_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_des_2 = _parse_prt_misc_des_2(d.pop("PrtMiscDes2", UNSET))

        def _parse_prt_misc_des_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_des_3 = _parse_prt_misc_des_3(d.pop("PrtMiscDes3", UNSET))

        def _parse_prt_misc_des_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_des_4 = _parse_prt_misc_des_4(d.pop("PrtMiscDes4", UNSET))

        def _parse_prt_misc_des_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_des_5 = _parse_prt_misc_des_5(d.pop("PrtMiscDes5", UNSET))

        def _parse_prt_misc_des_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_des_6 = _parse_prt_misc_des_6(d.pop("PrtMiscDes6", UNSET))

        def _parse_prt_misc_des_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_des_7 = _parse_prt_misc_des_7(d.pop("PrtMiscDes7", UNSET))

        def _parse_prt_misc_des_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_des_8 = _parse_prt_misc_des_8(d.pop("PrtMiscDes8", UNSET))

        def _parse_prt_misc_des_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_des_9 = _parse_prt_misc_des_9(d.pop("PrtMiscDes9", UNSET))

        def _parse_prt_misc_des_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_des_10 = _parse_prt_misc_des_10(d.pop("PrtMiscDes10", UNSET))

        def _parse_prt_misc_des_11(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_des_11 = _parse_prt_misc_des_11(d.pop("PrtMiscDes11", UNSET))

        def _parse_prt_misc_des_12(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_des_12 = _parse_prt_misc_des_12(d.pop("PrtMiscDes12", UNSET))

        def _parse_prt_misc_des_13(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_des_13 = _parse_prt_misc_des_13(d.pop("PrtMiscDes13", UNSET))

        def _parse_prt_misc_des_14(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_des_14 = _parse_prt_misc_des_14(d.pop("PrtMiscDes14", UNSET))

        def _parse_prt_misc_des_15(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_des_15 = _parse_prt_misc_des_15(d.pop("PrtMiscDes15", UNSET))

        def _parse_prt_misc_des_16(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_des_16 = _parse_prt_misc_des_16(d.pop("PrtMiscDes16", UNSET))

        def _parse_prt_misc_des_17(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_des_17 = _parse_prt_misc_des_17(d.pop("PrtMiscDes17", UNSET))

        def _parse_prt_misc_des_18(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_des_18 = _parse_prt_misc_des_18(d.pop("PrtMiscDes18", UNSET))

        def _parse_prt_misc_des_19(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_des_19 = _parse_prt_misc_des_19(d.pop("PrtMiscDes19", UNSET))

        def _parse_prt_misc_des_20(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_des_20 = _parse_prt_misc_des_20(d.pop("PrtMiscDes20", UNSET))

        def _parse_mca_misc_des_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_misc_des_1 = _parse_mca_misc_des_1(d.pop("McaMiscDes1", UNSET))

        def _parse_mca_misc_des_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_misc_des_2 = _parse_mca_misc_des_2(d.pop("McaMiscDes2", UNSET))

        def _parse_mca_misc_des_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_misc_des_3 = _parse_mca_misc_des_3(d.pop("McaMiscDes3", UNSET))

        def _parse_mca_misc_des_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_misc_des_4 = _parse_mca_misc_des_4(d.pop("McaMiscDes4", UNSET))

        def _parse_mca_misc_des_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_misc_des_5 = _parse_mca_misc_des_5(d.pop("McaMiscDes5", UNSET))

        def _parse_lbr_misc_des_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lbr_misc_des_1 = _parse_lbr_misc_des_1(d.pop("LbrMiscDes1", UNSET))

        def _parse_lbr_misc_des_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lbr_misc_des_2 = _parse_lbr_misc_des_2(d.pop("LbrMiscDes2", UNSET))

        def _parse_lbr_misc_des_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lbr_misc_des_3 = _parse_lbr_misc_des_3(d.pop("LbrMiscDes3", UNSET))

        def _parse_lbr_misc_des_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lbr_misc_des_4 = _parse_lbr_misc_des_4(d.pop("LbrMiscDes4", UNSET))

        def _parse_lbr_misc_des_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lbr_misc_des_5 = _parse_lbr_misc_des_5(d.pop("LbrMiscDes5", UNSET))

        def _parse_corp_misc_des_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_des_1 = _parse_corp_misc_des_1(d.pop("CorpMiscDes1", UNSET))

        def _parse_corp_misc_des_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_des_2 = _parse_corp_misc_des_2(d.pop("CorpMiscDes2", UNSET))

        def _parse_corp_misc_des_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_des_3 = _parse_corp_misc_des_3(d.pop("CorpMiscDes3", UNSET))

        def _parse_corp_misc_des_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_des_4 = _parse_corp_misc_des_4(d.pop("CorpMiscDes4", UNSET))

        def _parse_corp_misc_des_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_des_5 = _parse_corp_misc_des_5(d.pop("CorpMiscDes5", UNSET))

        def _parse_corp_misc_des_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_des_6 = _parse_corp_misc_des_6(d.pop("CorpMiscDes6", UNSET))

        def _parse_corp_misc_des_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_des_7 = _parse_corp_misc_des_7(d.pop("CorpMiscDes7", UNSET))

        def _parse_corp_misc_des_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_des_8 = _parse_corp_misc_des_8(d.pop("CorpMiscDes8", UNSET))

        def _parse_corp_misc_des_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_des_9 = _parse_corp_misc_des_9(d.pop("CorpMiscDes9", UNSET))

        def _parse_corp_misc_des_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_des_10 = _parse_corp_misc_des_10(d.pop("CorpMiscDes10", UNSET))

        def _parse_corp_misc_des_11(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_des_11 = _parse_corp_misc_des_11(d.pop("CorpMiscDes11", UNSET))

        def _parse_corp_misc_des_12(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_des_12 = _parse_corp_misc_des_12(d.pop("CorpMiscDes12", UNSET))

        def _parse_corp_misc_des_13(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_des_13 = _parse_corp_misc_des_13(d.pop("CorpMiscDes13", UNSET))

        def _parse_corp_misc_des_14(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_des_14 = _parse_corp_misc_des_14(d.pop("CorpMiscDes14", UNSET))

        def _parse_corp_misc_des_15(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_des_15 = _parse_corp_misc_des_15(d.pop("CorpMiscDes15", UNSET))

        def _parse_corp_misc_des_16(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_des_16 = _parse_corp_misc_des_16(d.pop("CorpMiscDes16", UNSET))

        def _parse_corp_misc_des_17(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_des_17 = _parse_corp_misc_des_17(d.pop("CorpMiscDes17", UNSET))

        def _parse_corp_misc_des_18(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_des_18 = _parse_corp_misc_des_18(d.pop("CorpMiscDes18", UNSET))

        def _parse_corp_misc_des_19(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_des_19 = _parse_corp_misc_des_19(d.pop("CorpMiscDes19", UNSET))

        def _parse_corp_misc_des_20(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_des_20 = _parse_corp_misc_des_20(d.pop("CorpMiscDes20", UNSET))

        def _parse_brn_misc_des_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_des_1 = _parse_brn_misc_des_1(d.pop("BrnMiscDes1", UNSET))

        def _parse_brn_misc_des_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_des_2 = _parse_brn_misc_des_2(d.pop("BrnMiscDes2", UNSET))

        def _parse_brn_misc_des_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_des_3 = _parse_brn_misc_des_3(d.pop("BrnMiscDes3", UNSET))

        def _parse_brn_misc_des_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_des_4 = _parse_brn_misc_des_4(d.pop("BrnMiscDes4", UNSET))

        def _parse_brn_misc_des_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_des_5 = _parse_brn_misc_des_5(d.pop("BrnMiscDes5", UNSET))

        def _parse_brn_misc_des_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_des_6 = _parse_brn_misc_des_6(d.pop("BrnMiscDes6", UNSET))

        def _parse_brn_misc_des_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_des_7 = _parse_brn_misc_des_7(d.pop("BrnMiscDes7", UNSET))

        def _parse_brn_misc_des_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_des_8 = _parse_brn_misc_des_8(d.pop("BrnMiscDes8", UNSET))

        def _parse_brn_misc_des_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_des_9 = _parse_brn_misc_des_9(d.pop("BrnMiscDes9", UNSET))

        def _parse_brn_misc_des_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_des_10 = _parse_brn_misc_des_10(d.pop("BrnMiscDes10", UNSET))

        def _parse_brn_misc_des_11(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_des_11 = _parse_brn_misc_des_11(d.pop("BrnMiscDes11", UNSET))

        def _parse_brn_misc_des_12(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_des_12 = _parse_brn_misc_des_12(d.pop("BrnMiscDes12", UNSET))

        def _parse_brn_misc_des_13(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_des_13 = _parse_brn_misc_des_13(d.pop("BrnMiscDes13", UNSET))

        def _parse_brn_misc_des_14(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_des_14 = _parse_brn_misc_des_14(d.pop("BrnMiscDes14", UNSET))

        def _parse_brn_misc_des_15(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_des_15 = _parse_brn_misc_des_15(d.pop("BrnMiscDes15", UNSET))

        def _parse_brn_misc_des_16(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_des_16 = _parse_brn_misc_des_16(d.pop("BrnMiscDes16", UNSET))

        def _parse_brn_misc_des_17(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_des_17 = _parse_brn_misc_des_17(d.pop("BrnMiscDes17", UNSET))

        def _parse_brn_misc_des_18(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_des_18 = _parse_brn_misc_des_18(d.pop("BrnMiscDes18", UNSET))

        def _parse_brn_misc_des_19(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_des_19 = _parse_brn_misc_des_19(d.pop("BrnMiscDes19", UNSET))

        def _parse_brn_misc_des_20(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_des_20 = _parse_brn_misc_des_20(d.pop("BrnMiscDes20", UNSET))

        unt_id_auto = d.pop("UntIdAuto", UNSET)

        unt_id_last = d.pop("UntIdLast", UNSET)

        def _parse_unt_misc_des_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_1 = _parse_unt_misc_des_1(d.pop("UntMiscDes1", UNSET))

        def _parse_unt_misc_des_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_2 = _parse_unt_misc_des_2(d.pop("UntMiscDes2", UNSET))

        def _parse_unt_misc_des_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_3 = _parse_unt_misc_des_3(d.pop("UntMiscDes3", UNSET))

        def _parse_unt_misc_des_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_4 = _parse_unt_misc_des_4(d.pop("UntMiscDes4", UNSET))

        def _parse_unt_misc_des_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_5 = _parse_unt_misc_des_5(d.pop("UntMiscDes5", UNSET))

        def _parse_unt_misc_des_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_6 = _parse_unt_misc_des_6(d.pop("UntMiscDes6", UNSET))

        def _parse_unt_misc_des_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_7 = _parse_unt_misc_des_7(d.pop("UntMiscDes7", UNSET))

        def _parse_unt_misc_des_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_8 = _parse_unt_misc_des_8(d.pop("UntMiscDes8", UNSET))

        def _parse_unt_misc_des_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_9 = _parse_unt_misc_des_9(d.pop("UntMiscDes9", UNSET))

        def _parse_unt_misc_des_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_10 = _parse_unt_misc_des_10(d.pop("UntMiscDes10", UNSET))

        def _parse_unt_misc_des_11(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_11 = _parse_unt_misc_des_11(d.pop("UntMiscDes11", UNSET))

        def _parse_unt_misc_des_12(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_12 = _parse_unt_misc_des_12(d.pop("UntMiscDes12", UNSET))

        def _parse_unt_misc_des_13(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_13 = _parse_unt_misc_des_13(d.pop("UntMiscDes13", UNSET))

        def _parse_unt_misc_des_14(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_14 = _parse_unt_misc_des_14(d.pop("UntMiscDes14", UNSET))

        def _parse_unt_misc_des_15(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_15 = _parse_unt_misc_des_15(d.pop("UntMiscDes15", UNSET))

        def _parse_unt_misc_des_16(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_16 = _parse_unt_misc_des_16(d.pop("UntMiscDes16", UNSET))

        def _parse_unt_misc_des_17(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_17 = _parse_unt_misc_des_17(d.pop("UntMiscDes17", UNSET))

        def _parse_unt_misc_des_18(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_18 = _parse_unt_misc_des_18(d.pop("UntMiscDes18", UNSET))

        def _parse_unt_misc_des_19(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_19 = _parse_unt_misc_des_19(d.pop("UntMiscDes19", UNSET))

        def _parse_unt_misc_des_20(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_20 = _parse_unt_misc_des_20(d.pop("UntMiscDes20", UNSET))

        def _parse_unt_misc_des_21(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_21 = _parse_unt_misc_des_21(d.pop("UntMiscDes21", UNSET))

        def _parse_unt_misc_des_22(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_22 = _parse_unt_misc_des_22(d.pop("UntMiscDes22", UNSET))

        def _parse_unt_misc_des_23(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_23 = _parse_unt_misc_des_23(d.pop("UntMiscDes23", UNSET))

        def _parse_unt_misc_des_24(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_24 = _parse_unt_misc_des_24(d.pop("UntMiscDes24", UNSET))

        def _parse_unt_misc_des_25(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_25 = _parse_unt_misc_des_25(d.pop("UntMiscDes25", UNSET))

        def _parse_unt_misc_des_26(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_26 = _parse_unt_misc_des_26(d.pop("UntMiscDes26", UNSET))

        def _parse_unt_misc_des_27(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_27 = _parse_unt_misc_des_27(d.pop("UntMiscDes27", UNSET))

        def _parse_unt_misc_des_28(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_28 = _parse_unt_misc_des_28(d.pop("UntMiscDes28", UNSET))

        def _parse_unt_misc_des_29(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_29 = _parse_unt_misc_des_29(d.pop("UntMiscDes29", UNSET))

        def _parse_unt_misc_des_30(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_30 = _parse_unt_misc_des_30(d.pop("UntMiscDes30", UNSET))

        def _parse_unt_misc_des_31(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_31 = _parse_unt_misc_des_31(d.pop("UntMiscDes31", UNSET))

        def _parse_unt_misc_des_32(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_32 = _parse_unt_misc_des_32(d.pop("UntMiscDes32", UNSET))

        def _parse_unt_misc_des_33(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_33 = _parse_unt_misc_des_33(d.pop("UntMiscDes33", UNSET))

        def _parse_unt_misc_des_34(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_34 = _parse_unt_misc_des_34(d.pop("UntMiscDes34", UNSET))

        def _parse_unt_misc_des_35(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_35 = _parse_unt_misc_des_35(d.pop("UntMiscDes35", UNSET))

        def _parse_unt_misc_des_36(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_36 = _parse_unt_misc_des_36(d.pop("UntMiscDes36", UNSET))

        def _parse_unt_misc_des_37(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_37 = _parse_unt_misc_des_37(d.pop("UntMiscDes37", UNSET))

        def _parse_unt_misc_des_38(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_38 = _parse_unt_misc_des_38(d.pop("UntMiscDes38", UNSET))

        def _parse_unt_misc_des_39(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_39 = _parse_unt_misc_des_39(d.pop("UntMiscDes39", UNSET))

        def _parse_unt_misc_des_40(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_misc_des_40 = _parse_unt_misc_des_40(d.pop("UntMiscDes40", UNSET))

        def _parse_sls_misc_des_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_1 = _parse_sls_misc_des_1(d.pop("SlsMiscDes1", UNSET))

        def _parse_sls_misc_des_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_2 = _parse_sls_misc_des_2(d.pop("SlsMiscDes2", UNSET))

        def _parse_sls_misc_des_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_3 = _parse_sls_misc_des_3(d.pop("SlsMiscDes3", UNSET))

        def _parse_sls_misc_des_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_4 = _parse_sls_misc_des_4(d.pop("SlsMiscDes4", UNSET))

        def _parse_sls_misc_des_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_5 = _parse_sls_misc_des_5(d.pop("SlsMiscDes5", UNSET))

        def _parse_sls_misc_des_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_6 = _parse_sls_misc_des_6(d.pop("SlsMiscDes6", UNSET))

        def _parse_sls_misc_des_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_7 = _parse_sls_misc_des_7(d.pop("SlsMiscDes7", UNSET))

        def _parse_sls_misc_des_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_8 = _parse_sls_misc_des_8(d.pop("SlsMiscDes8", UNSET))

        def _parse_sls_misc_des_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_9 = _parse_sls_misc_des_9(d.pop("SlsMiscDes9", UNSET))

        def _parse_sls_misc_des_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_10 = _parse_sls_misc_des_10(d.pop("SlsMiscDes10", UNSET))

        def _parse_sls_misc_des_11(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_11 = _parse_sls_misc_des_11(d.pop("SlsMiscDes11", UNSET))

        def _parse_sls_misc_des_12(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_12 = _parse_sls_misc_des_12(d.pop("SlsMiscDes12", UNSET))

        def _parse_sls_misc_des_13(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_13 = _parse_sls_misc_des_13(d.pop("SlsMiscDes13", UNSET))

        def _parse_sls_misc_des_14(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_14 = _parse_sls_misc_des_14(d.pop("SlsMiscDes14", UNSET))

        def _parse_sls_misc_des_15(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_15 = _parse_sls_misc_des_15(d.pop("SlsMiscDes15", UNSET))

        def _parse_sls_misc_des_16(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_16 = _parse_sls_misc_des_16(d.pop("SlsMiscDes16", UNSET))

        def _parse_sls_misc_des_17(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_17 = _parse_sls_misc_des_17(d.pop("SlsMiscDes17", UNSET))

        def _parse_sls_misc_des_18(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_18 = _parse_sls_misc_des_18(d.pop("SlsMiscDes18", UNSET))

        def _parse_sls_misc_des_19(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_19 = _parse_sls_misc_des_19(d.pop("SlsMiscDes19", UNSET))

        def _parse_sls_misc_des_20(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_20 = _parse_sls_misc_des_20(d.pop("SlsMiscDes20", UNSET))

        def _parse_sls_misc_des_21(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_21 = _parse_sls_misc_des_21(d.pop("SlsMiscDes21", UNSET))

        def _parse_sls_misc_des_22(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_22 = _parse_sls_misc_des_22(d.pop("SlsMiscDes22", UNSET))

        def _parse_sls_misc_des_23(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_23 = _parse_sls_misc_des_23(d.pop("SlsMiscDes23", UNSET))

        def _parse_sls_misc_des_24(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_24 = _parse_sls_misc_des_24(d.pop("SlsMiscDes24", UNSET))

        def _parse_sls_misc_des_25(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_25 = _parse_sls_misc_des_25(d.pop("SlsMiscDes25", UNSET))

        def _parse_sls_misc_des_26(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_26 = _parse_sls_misc_des_26(d.pop("SlsMiscDes26", UNSET))

        def _parse_sls_misc_des_27(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_27 = _parse_sls_misc_des_27(d.pop("SlsMiscDes27", UNSET))

        def _parse_sls_misc_des_28(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_28 = _parse_sls_misc_des_28(d.pop("SlsMiscDes28", UNSET))

        def _parse_sls_misc_des_29(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_29 = _parse_sls_misc_des_29(d.pop("SlsMiscDes29", UNSET))

        def _parse_sls_misc_des_30(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_30 = _parse_sls_misc_des_30(d.pop("SlsMiscDes30", UNSET))

        def _parse_sls_misc_des_31(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_31 = _parse_sls_misc_des_31(d.pop("SlsMiscDes31", UNSET))

        def _parse_sls_misc_des_32(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_32 = _parse_sls_misc_des_32(d.pop("SlsMiscDes32", UNSET))

        def _parse_sls_misc_des_33(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_33 = _parse_sls_misc_des_33(d.pop("SlsMiscDes33", UNSET))

        def _parse_sls_misc_des_34(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_34 = _parse_sls_misc_des_34(d.pop("SlsMiscDes34", UNSET))

        def _parse_sls_misc_des_35(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_35 = _parse_sls_misc_des_35(d.pop("SlsMiscDes35", UNSET))

        def _parse_sls_misc_des_36(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_36 = _parse_sls_misc_des_36(d.pop("SlsMiscDes36", UNSET))

        def _parse_sls_misc_des_37(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_37 = _parse_sls_misc_des_37(d.pop("SlsMiscDes37", UNSET))

        def _parse_sls_misc_des_38(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_38 = _parse_sls_misc_des_38(d.pop("SlsMiscDes38", UNSET))

        def _parse_sls_misc_des_39(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_39 = _parse_sls_misc_des_39(d.pop("SlsMiscDes39", UNSET))

        def _parse_sls_misc_des_40(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_misc_des_40 = _parse_sls_misc_des_40(d.pop("SlsMiscDes40", UNSET))

        country_code = d.pop("CountryCode", UNSET)

        def _parse_tax_des_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_des_1 = _parse_tax_des_1(d.pop("TaxDes1", UNSET))

        def _parse_tax_des_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_des_2 = _parse_tax_des_2(d.pop("TaxDes2", UNSET))

        def _parse_mls_misc_des_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_des_1 = _parse_mls_misc_des_1(d.pop("MlsMiscDes1", UNSET))

        def _parse_mls_misc_des_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_des_2 = _parse_mls_misc_des_2(d.pop("MlsMiscDes2", UNSET))

        def _parse_mls_misc_des_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_des_3 = _parse_mls_misc_des_3(d.pop("MlsMiscDes3", UNSET))

        def _parse_mls_misc_des_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_des_4 = _parse_mls_misc_des_4(d.pop("MlsMiscDes4", UNSET))

        def _parse_mls_misc_des_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_des_5 = _parse_mls_misc_des_5(d.pop("MlsMiscDes5", UNSET))

        def _parse_mls_misc_des_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_des_6 = _parse_mls_misc_des_6(d.pop("MlsMiscDes6", UNSET))

        def _parse_mls_misc_des_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_des_7 = _parse_mls_misc_des_7(d.pop("MlsMiscDes7", UNSET))

        def _parse_mls_misc_des_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_des_8 = _parse_mls_misc_des_8(d.pop("MlsMiscDes8", UNSET))

        def _parse_mls_misc_des_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_des_9 = _parse_mls_misc_des_9(d.pop("MlsMiscDes9", UNSET))

        def _parse_mls_misc_des_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_des_10 = _parse_mls_misc_des_10(d.pop("MlsMiscDes10", UNSET))

        def _parse_mls_misc_des_11(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_des_11 = _parse_mls_misc_des_11(d.pop("MlsMiscDes11", UNSET))

        def _parse_mls_misc_des_12(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_des_12 = _parse_mls_misc_des_12(d.pop("MlsMiscDes12", UNSET))

        def _parse_mls_misc_des_13(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_des_13 = _parse_mls_misc_des_13(d.pop("MlsMiscDes13", UNSET))

        def _parse_mls_misc_des_14(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_des_14 = _parse_mls_misc_des_14(d.pop("MlsMiscDes14", UNSET))

        def _parse_mls_misc_des_15(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_des_15 = _parse_mls_misc_des_15(d.pop("MlsMiscDes15", UNSET))

        def _parse_mls_misc_des_16(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_des_16 = _parse_mls_misc_des_16(d.pop("MlsMiscDes16", UNSET))

        def _parse_mls_misc_des_17(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_des_17 = _parse_mls_misc_des_17(d.pop("MlsMiscDes17", UNSET))

        def _parse_mls_misc_des_18(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_des_18 = _parse_mls_misc_des_18(d.pop("MlsMiscDes18", UNSET))

        def _parse_mls_misc_des_19(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_des_19 = _parse_mls_misc_des_19(d.pop("MlsMiscDes19", UNSET))

        def _parse_mls_misc_des_20(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_des_20 = _parse_mls_misc_des_20(d.pop("MlsMiscDes20", UNSET))

        def _parse_mls_vin_misc_des_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_des_1 = _parse_mls_vin_misc_des_1(d.pop("MlsVinMiscDes1", UNSET))

        def _parse_mls_vin_misc_des_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_des_2 = _parse_mls_vin_misc_des_2(d.pop("MlsVinMiscDes2", UNSET))

        def _parse_mls_vin_misc_des_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_des_3 = _parse_mls_vin_misc_des_3(d.pop("MlsVinMiscDes3", UNSET))

        def _parse_mls_vin_misc_des_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_des_4 = _parse_mls_vin_misc_des_4(d.pop("MlsVinMiscDes4", UNSET))

        def _parse_mls_vin_misc_des_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_des_5 = _parse_mls_vin_misc_des_5(d.pop("MlsVinMiscDes5", UNSET))

        def _parse_mls_vin_misc_des_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_des_6 = _parse_mls_vin_misc_des_6(d.pop("MlsVinMiscDes6", UNSET))

        def _parse_mls_vin_misc_des_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_des_7 = _parse_mls_vin_misc_des_7(d.pop("MlsVinMiscDes7", UNSET))

        def _parse_mls_vin_misc_des_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_des_8 = _parse_mls_vin_misc_des_8(d.pop("MlsVinMiscDes8", UNSET))

        def _parse_mls_vin_misc_des_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_des_9 = _parse_mls_vin_misc_des_9(d.pop("MlsVinMiscDes9", UNSET))

        def _parse_mls_vin_misc_des_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_des_10 = _parse_mls_vin_misc_des_10(d.pop("MlsVinMiscDes10", UNSET))

        def _parse_mls_vin_misc_des_11(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_des_11 = _parse_mls_vin_misc_des_11(d.pop("MlsVinMiscDes11", UNSET))

        def _parse_mls_vin_misc_des_12(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_des_12 = _parse_mls_vin_misc_des_12(d.pop("MlsVinMiscDes12", UNSET))

        def _parse_mls_vin_misc_des_13(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_des_13 = _parse_mls_vin_misc_des_13(d.pop("MlsVinMiscDes13", UNSET))

        def _parse_mls_vin_misc_des_14(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_des_14 = _parse_mls_vin_misc_des_14(d.pop("MlsVinMiscDes14", UNSET))

        def _parse_mls_vin_misc_des_15(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_des_15 = _parse_mls_vin_misc_des_15(d.pop("MlsVinMiscDes15", UNSET))

        def _parse_mls_vin_misc_des_16(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_des_16 = _parse_mls_vin_misc_des_16(d.pop("MlsVinMiscDes16", UNSET))

        def _parse_mls_vin_misc_des_17(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_des_17 = _parse_mls_vin_misc_des_17(d.pop("MlsVinMiscDes17", UNSET))

        def _parse_mls_vin_misc_des_18(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_des_18 = _parse_mls_vin_misc_des_18(d.pop("MlsVinMiscDes18", UNSET))

        def _parse_mls_vin_misc_des_19(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_des_19 = _parse_mls_vin_misc_des_19(d.pop("MlsVinMiscDes19", UNSET))

        def _parse_mls_vin_misc_des_20(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_des_20 = _parse_mls_vin_misc_des_20(d.pop("MlsVinMiscDes20", UNSET))

        exchange_rate_pur = d.pop("ExchangeRatePur", UNSET)

        exchange_rate_sls = d.pop("ExchangeRateSls", UNSET)

        ast_id_auto = d.pop("AstIdAuto", UNSET)

        ast_id_last = d.pop("AstIdLast", UNSET)

        def _parse_ast_misc_des_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_des_1 = _parse_ast_misc_des_1(d.pop("AstMiscDes1", UNSET))

        def _parse_ast_misc_des_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_des_2 = _parse_ast_misc_des_2(d.pop("AstMiscDes2", UNSET))

        def _parse_ast_misc_des_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_des_3 = _parse_ast_misc_des_3(d.pop("AstMiscDes3", UNSET))

        def _parse_ast_misc_des_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_des_4 = _parse_ast_misc_des_4(d.pop("AstMiscDes4", UNSET))

        def _parse_ast_misc_des_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_des_5 = _parse_ast_misc_des_5(d.pop("AstMiscDes5", UNSET))

        def _parse_ast_misc_des_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_des_6 = _parse_ast_misc_des_6(d.pop("AstMiscDes6", UNSET))

        def _parse_ast_misc_des_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_des_7 = _parse_ast_misc_des_7(d.pop("AstMiscDes7", UNSET))

        def _parse_ast_misc_des_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_des_8 = _parse_ast_misc_des_8(d.pop("AstMiscDes8", UNSET))

        def _parse_ast_misc_des_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_des_9 = _parse_ast_misc_des_9(d.pop("AstMiscDes9", UNSET))

        def _parse_ast_misc_des_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_des_10 = _parse_ast_misc_des_10(d.pop("AstMiscDes10", UNSET))

        def _parse_ast_misc_des_11(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_des_11 = _parse_ast_misc_des_11(d.pop("AstMiscDes11", UNSET))

        def _parse_ast_misc_des_12(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_des_12 = _parse_ast_misc_des_12(d.pop("AstMiscDes12", UNSET))

        def _parse_ast_misc_des_13(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_des_13 = _parse_ast_misc_des_13(d.pop("AstMiscDes13", UNSET))

        def _parse_ast_misc_des_14(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_des_14 = _parse_ast_misc_des_14(d.pop("AstMiscDes14", UNSET))

        def _parse_ast_misc_des_15(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_des_15 = _parse_ast_misc_des_15(d.pop("AstMiscDes15", UNSET))

        def _parse_ast_misc_des_16(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_des_16 = _parse_ast_misc_des_16(d.pop("AstMiscDes16", UNSET))

        def _parse_ast_misc_des_17(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_des_17 = _parse_ast_misc_des_17(d.pop("AstMiscDes17", UNSET))

        def _parse_ast_misc_des_18(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_des_18 = _parse_ast_misc_des_18(d.pop("AstMiscDes18", UNSET))

        def _parse_ast_misc_des_19(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_des_19 = _parse_ast_misc_des_19(d.pop("AstMiscDes19", UNSET))

        def _parse_ast_misc_des_20(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_misc_des_20 = _parse_ast_misc_des_20(d.pop("AstMiscDes20", UNSET))

        def _parse_azure_ad_client_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        azure_ad_client_id = _parse_azure_ad_client_id(d.pop("AzureADClientID", UNSET))

        def _parse_azure_ad_tenant_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        azure_ad_tenant_id = _parse_azure_ad_tenant_id(d.pop("AzureADTenantID", UNSET))

        def _parse_azure_ad_instance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        azure_ad_instance = _parse_azure_ad_instance(d.pop("AzureADInstance", UNSET))

        precision_parts = d.pop("PrecisionParts", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        coctl = cls(
            id=id,
            serial_nbr=serial_nbr,
            generation_delimiter=generation_delimiter,
            emp_id_auto=emp_id_auto,
            emp_id_last=emp_id_last,
            emp_misc_des_1=emp_misc_des_1,
            emp_misc_des_2=emp_misc_des_2,
            emp_misc_des_3=emp_misc_des_3,
            emp_misc_des_4=emp_misc_des_4,
            emp_misc_des_5=emp_misc_des_5,
            cus_id_auto=cus_id_auto,
            cus_id_last=cus_id_last,
            cus_misc_des_1=cus_misc_des_1,
            cus_misc_des_2=cus_misc_des_2,
            cus_misc_des_3=cus_misc_des_3,
            cus_misc_des_4=cus_misc_des_4,
            cus_misc_des_5=cus_misc_des_5,
            cus_misc_des_6=cus_misc_des_6,
            cus_misc_des_7=cus_misc_des_7,
            cus_misc_des_8=cus_misc_des_8,
            cus_misc_des_9=cus_misc_des_9,
            cus_misc_des_10=cus_misc_des_10,
            cus_misc_des_11=cus_misc_des_11,
            cus_misc_des_12=cus_misc_des_12,
            cus_misc_des_13=cus_misc_des_13,
            cus_misc_des_14=cus_misc_des_14,
            cus_misc_des_15=cus_misc_des_15,
            cus_misc_des_16=cus_misc_des_16,
            cus_misc_des_17=cus_misc_des_17,
            cus_misc_des_18=cus_misc_des_18,
            cus_misc_des_19=cus_misc_des_19,
            cus_misc_des_20=cus_misc_des_20,
            ven_id_auto=ven_id_auto,
            ven_id_last=ven_id_last,
            ven_misc_des_1=ven_misc_des_1,
            ven_misc_des_2=ven_misc_des_2,
            ven_misc_des_3=ven_misc_des_3,
            ven_misc_des_4=ven_misc_des_4,
            ven_misc_des_5=ven_misc_des_5,
            prt_misc_des_1=prt_misc_des_1,
            prt_misc_des_2=prt_misc_des_2,
            prt_misc_des_3=prt_misc_des_3,
            prt_misc_des_4=prt_misc_des_4,
            prt_misc_des_5=prt_misc_des_5,
            prt_misc_des_6=prt_misc_des_6,
            prt_misc_des_7=prt_misc_des_7,
            prt_misc_des_8=prt_misc_des_8,
            prt_misc_des_9=prt_misc_des_9,
            prt_misc_des_10=prt_misc_des_10,
            prt_misc_des_11=prt_misc_des_11,
            prt_misc_des_12=prt_misc_des_12,
            prt_misc_des_13=prt_misc_des_13,
            prt_misc_des_14=prt_misc_des_14,
            prt_misc_des_15=prt_misc_des_15,
            prt_misc_des_16=prt_misc_des_16,
            prt_misc_des_17=prt_misc_des_17,
            prt_misc_des_18=prt_misc_des_18,
            prt_misc_des_19=prt_misc_des_19,
            prt_misc_des_20=prt_misc_des_20,
            mca_misc_des_1=mca_misc_des_1,
            mca_misc_des_2=mca_misc_des_2,
            mca_misc_des_3=mca_misc_des_3,
            mca_misc_des_4=mca_misc_des_4,
            mca_misc_des_5=mca_misc_des_5,
            lbr_misc_des_1=lbr_misc_des_1,
            lbr_misc_des_2=lbr_misc_des_2,
            lbr_misc_des_3=lbr_misc_des_3,
            lbr_misc_des_4=lbr_misc_des_4,
            lbr_misc_des_5=lbr_misc_des_5,
            corp_misc_des_1=corp_misc_des_1,
            corp_misc_des_2=corp_misc_des_2,
            corp_misc_des_3=corp_misc_des_3,
            corp_misc_des_4=corp_misc_des_4,
            corp_misc_des_5=corp_misc_des_5,
            corp_misc_des_6=corp_misc_des_6,
            corp_misc_des_7=corp_misc_des_7,
            corp_misc_des_8=corp_misc_des_8,
            corp_misc_des_9=corp_misc_des_9,
            corp_misc_des_10=corp_misc_des_10,
            corp_misc_des_11=corp_misc_des_11,
            corp_misc_des_12=corp_misc_des_12,
            corp_misc_des_13=corp_misc_des_13,
            corp_misc_des_14=corp_misc_des_14,
            corp_misc_des_15=corp_misc_des_15,
            corp_misc_des_16=corp_misc_des_16,
            corp_misc_des_17=corp_misc_des_17,
            corp_misc_des_18=corp_misc_des_18,
            corp_misc_des_19=corp_misc_des_19,
            corp_misc_des_20=corp_misc_des_20,
            brn_misc_des_1=brn_misc_des_1,
            brn_misc_des_2=brn_misc_des_2,
            brn_misc_des_3=brn_misc_des_3,
            brn_misc_des_4=brn_misc_des_4,
            brn_misc_des_5=brn_misc_des_5,
            brn_misc_des_6=brn_misc_des_6,
            brn_misc_des_7=brn_misc_des_7,
            brn_misc_des_8=brn_misc_des_8,
            brn_misc_des_9=brn_misc_des_9,
            brn_misc_des_10=brn_misc_des_10,
            brn_misc_des_11=brn_misc_des_11,
            brn_misc_des_12=brn_misc_des_12,
            brn_misc_des_13=brn_misc_des_13,
            brn_misc_des_14=brn_misc_des_14,
            brn_misc_des_15=brn_misc_des_15,
            brn_misc_des_16=brn_misc_des_16,
            brn_misc_des_17=brn_misc_des_17,
            brn_misc_des_18=brn_misc_des_18,
            brn_misc_des_19=brn_misc_des_19,
            brn_misc_des_20=brn_misc_des_20,
            unt_id_auto=unt_id_auto,
            unt_id_last=unt_id_last,
            unt_misc_des_1=unt_misc_des_1,
            unt_misc_des_2=unt_misc_des_2,
            unt_misc_des_3=unt_misc_des_3,
            unt_misc_des_4=unt_misc_des_4,
            unt_misc_des_5=unt_misc_des_5,
            unt_misc_des_6=unt_misc_des_6,
            unt_misc_des_7=unt_misc_des_7,
            unt_misc_des_8=unt_misc_des_8,
            unt_misc_des_9=unt_misc_des_9,
            unt_misc_des_10=unt_misc_des_10,
            unt_misc_des_11=unt_misc_des_11,
            unt_misc_des_12=unt_misc_des_12,
            unt_misc_des_13=unt_misc_des_13,
            unt_misc_des_14=unt_misc_des_14,
            unt_misc_des_15=unt_misc_des_15,
            unt_misc_des_16=unt_misc_des_16,
            unt_misc_des_17=unt_misc_des_17,
            unt_misc_des_18=unt_misc_des_18,
            unt_misc_des_19=unt_misc_des_19,
            unt_misc_des_20=unt_misc_des_20,
            unt_misc_des_21=unt_misc_des_21,
            unt_misc_des_22=unt_misc_des_22,
            unt_misc_des_23=unt_misc_des_23,
            unt_misc_des_24=unt_misc_des_24,
            unt_misc_des_25=unt_misc_des_25,
            unt_misc_des_26=unt_misc_des_26,
            unt_misc_des_27=unt_misc_des_27,
            unt_misc_des_28=unt_misc_des_28,
            unt_misc_des_29=unt_misc_des_29,
            unt_misc_des_30=unt_misc_des_30,
            unt_misc_des_31=unt_misc_des_31,
            unt_misc_des_32=unt_misc_des_32,
            unt_misc_des_33=unt_misc_des_33,
            unt_misc_des_34=unt_misc_des_34,
            unt_misc_des_35=unt_misc_des_35,
            unt_misc_des_36=unt_misc_des_36,
            unt_misc_des_37=unt_misc_des_37,
            unt_misc_des_38=unt_misc_des_38,
            unt_misc_des_39=unt_misc_des_39,
            unt_misc_des_40=unt_misc_des_40,
            sls_misc_des_1=sls_misc_des_1,
            sls_misc_des_2=sls_misc_des_2,
            sls_misc_des_3=sls_misc_des_3,
            sls_misc_des_4=sls_misc_des_4,
            sls_misc_des_5=sls_misc_des_5,
            sls_misc_des_6=sls_misc_des_6,
            sls_misc_des_7=sls_misc_des_7,
            sls_misc_des_8=sls_misc_des_8,
            sls_misc_des_9=sls_misc_des_9,
            sls_misc_des_10=sls_misc_des_10,
            sls_misc_des_11=sls_misc_des_11,
            sls_misc_des_12=sls_misc_des_12,
            sls_misc_des_13=sls_misc_des_13,
            sls_misc_des_14=sls_misc_des_14,
            sls_misc_des_15=sls_misc_des_15,
            sls_misc_des_16=sls_misc_des_16,
            sls_misc_des_17=sls_misc_des_17,
            sls_misc_des_18=sls_misc_des_18,
            sls_misc_des_19=sls_misc_des_19,
            sls_misc_des_20=sls_misc_des_20,
            sls_misc_des_21=sls_misc_des_21,
            sls_misc_des_22=sls_misc_des_22,
            sls_misc_des_23=sls_misc_des_23,
            sls_misc_des_24=sls_misc_des_24,
            sls_misc_des_25=sls_misc_des_25,
            sls_misc_des_26=sls_misc_des_26,
            sls_misc_des_27=sls_misc_des_27,
            sls_misc_des_28=sls_misc_des_28,
            sls_misc_des_29=sls_misc_des_29,
            sls_misc_des_30=sls_misc_des_30,
            sls_misc_des_31=sls_misc_des_31,
            sls_misc_des_32=sls_misc_des_32,
            sls_misc_des_33=sls_misc_des_33,
            sls_misc_des_34=sls_misc_des_34,
            sls_misc_des_35=sls_misc_des_35,
            sls_misc_des_36=sls_misc_des_36,
            sls_misc_des_37=sls_misc_des_37,
            sls_misc_des_38=sls_misc_des_38,
            sls_misc_des_39=sls_misc_des_39,
            sls_misc_des_40=sls_misc_des_40,
            country_code=country_code,
            tax_des_1=tax_des_1,
            tax_des_2=tax_des_2,
            mls_misc_des_1=mls_misc_des_1,
            mls_misc_des_2=mls_misc_des_2,
            mls_misc_des_3=mls_misc_des_3,
            mls_misc_des_4=mls_misc_des_4,
            mls_misc_des_5=mls_misc_des_5,
            mls_misc_des_6=mls_misc_des_6,
            mls_misc_des_7=mls_misc_des_7,
            mls_misc_des_8=mls_misc_des_8,
            mls_misc_des_9=mls_misc_des_9,
            mls_misc_des_10=mls_misc_des_10,
            mls_misc_des_11=mls_misc_des_11,
            mls_misc_des_12=mls_misc_des_12,
            mls_misc_des_13=mls_misc_des_13,
            mls_misc_des_14=mls_misc_des_14,
            mls_misc_des_15=mls_misc_des_15,
            mls_misc_des_16=mls_misc_des_16,
            mls_misc_des_17=mls_misc_des_17,
            mls_misc_des_18=mls_misc_des_18,
            mls_misc_des_19=mls_misc_des_19,
            mls_misc_des_20=mls_misc_des_20,
            mls_vin_misc_des_1=mls_vin_misc_des_1,
            mls_vin_misc_des_2=mls_vin_misc_des_2,
            mls_vin_misc_des_3=mls_vin_misc_des_3,
            mls_vin_misc_des_4=mls_vin_misc_des_4,
            mls_vin_misc_des_5=mls_vin_misc_des_5,
            mls_vin_misc_des_6=mls_vin_misc_des_6,
            mls_vin_misc_des_7=mls_vin_misc_des_7,
            mls_vin_misc_des_8=mls_vin_misc_des_8,
            mls_vin_misc_des_9=mls_vin_misc_des_9,
            mls_vin_misc_des_10=mls_vin_misc_des_10,
            mls_vin_misc_des_11=mls_vin_misc_des_11,
            mls_vin_misc_des_12=mls_vin_misc_des_12,
            mls_vin_misc_des_13=mls_vin_misc_des_13,
            mls_vin_misc_des_14=mls_vin_misc_des_14,
            mls_vin_misc_des_15=mls_vin_misc_des_15,
            mls_vin_misc_des_16=mls_vin_misc_des_16,
            mls_vin_misc_des_17=mls_vin_misc_des_17,
            mls_vin_misc_des_18=mls_vin_misc_des_18,
            mls_vin_misc_des_19=mls_vin_misc_des_19,
            mls_vin_misc_des_20=mls_vin_misc_des_20,
            exchange_rate_pur=exchange_rate_pur,
            exchange_rate_sls=exchange_rate_sls,
            ast_id_auto=ast_id_auto,
            ast_id_last=ast_id_last,
            ast_misc_des_1=ast_misc_des_1,
            ast_misc_des_2=ast_misc_des_2,
            ast_misc_des_3=ast_misc_des_3,
            ast_misc_des_4=ast_misc_des_4,
            ast_misc_des_5=ast_misc_des_5,
            ast_misc_des_6=ast_misc_des_6,
            ast_misc_des_7=ast_misc_des_7,
            ast_misc_des_8=ast_misc_des_8,
            ast_misc_des_9=ast_misc_des_9,
            ast_misc_des_10=ast_misc_des_10,
            ast_misc_des_11=ast_misc_des_11,
            ast_misc_des_12=ast_misc_des_12,
            ast_misc_des_13=ast_misc_des_13,
            ast_misc_des_14=ast_misc_des_14,
            ast_misc_des_15=ast_misc_des_15,
            ast_misc_des_16=ast_misc_des_16,
            ast_misc_des_17=ast_misc_des_17,
            ast_misc_des_18=ast_misc_des_18,
            ast_misc_des_19=ast_misc_des_19,
            ast_misc_des_20=ast_misc_des_20,
            azure_ad_client_id=azure_ad_client_id,
            azure_ad_tenant_id=azure_ad_tenant_id,
            azure_ad_instance=azure_ad_instance,
            precision_parts=precision_parts,
            ts=ts,
        )

        return coctl
