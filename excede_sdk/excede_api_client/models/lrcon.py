from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="LRCON")


@_attrs_define
class LRCON:
    id: None | str | Unset = UNSET
    con_typ_id: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    cus_name: None | str | Unset = UNSET
    cus_addr_1: None | str | Unset = UNSET
    cus_addr_2: None | str | Unset = UNSET
    cus_city: None | str | Unset = UNSET
    cus_county: None | str | Unset = UNSET
    cus_state: None | str | Unset = UNSET
    cus_post: None | str | Unset = UNSET
    cus_phone: None | str | Unset = UNSET
    cus_pur_nbr: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    bill_cus_id: None | str | Unset = UNSET
    bill_cus_name: None | str | Unset = UNSET
    drv_id: None | str | Unset = UNSET
    ins_id_liab: int | None | Unset = UNSET
    ins_emp_id_liab: None | str | Unset = UNSET
    ins_id_coll: int | None | Unset = UNSET
    ins_emp_id_coll: None | str | Unset = UNSET
    ins_id_comp: int | None | Unset = UNSET
    ins_emp_id_comp: None | str | Unset = UNSET
    date_pickup: datetime.datetime | Unset = UNSET
    date_return: datetime.datetime | Unset = UNSET
    dep_reqd: int | Unset = UNSET
    unused_dep_refund: int | Unset = UNSET
    refund_receiver: None | str | Unset = UNSET
    emp_id_rev: None | str | Unset = UNSET
    trm_id: None | str | Unset = UNSET
    freq_trm_id: None | str | Unset = UNSET
    tax_id: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    emp_id_spn: None | str | Unset = UNSET
    count_items: int | Unset = UNSET
    max_prd: int | Unset = UNSET
    next_prd: int | Unset = UNSET
    amt_cost: float | Unset = UNSET
    amt_subtotal: float | Unset = UNSET
    amt_tax_1: float | Unset = UNSET
    amt_tax_2: float | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_prev: datetime.datetime | Unset = UNSET
    date_next: datetime.datetime | Unset = UNSET
    status: int | Unset = UNSET
    vh_typ_id: None | str | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        con_typ_id: None | str | Unset
        if isinstance(self.con_typ_id, Unset):
            con_typ_id = UNSET
        else:
            con_typ_id = self.con_typ_id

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

        cus_phone: None | str | Unset
        if isinstance(self.cus_phone, Unset):
            cus_phone = UNSET
        else:
            cus_phone = self.cus_phone

        cus_pur_nbr: None | str | Unset
        if isinstance(self.cus_pur_nbr, Unset):
            cus_pur_nbr = UNSET
        else:
            cus_pur_nbr = self.cus_pur_nbr

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        bill_cus_id: None | str | Unset
        if isinstance(self.bill_cus_id, Unset):
            bill_cus_id = UNSET
        else:
            bill_cus_id = self.bill_cus_id

        bill_cus_name: None | str | Unset
        if isinstance(self.bill_cus_name, Unset):
            bill_cus_name = UNSET
        else:
            bill_cus_name = self.bill_cus_name

        drv_id: None | str | Unset
        if isinstance(self.drv_id, Unset):
            drv_id = UNSET
        else:
            drv_id = self.drv_id

        ins_id_liab: int | None | Unset
        if isinstance(self.ins_id_liab, Unset):
            ins_id_liab = UNSET
        else:
            ins_id_liab = self.ins_id_liab

        ins_emp_id_liab: None | str | Unset
        if isinstance(self.ins_emp_id_liab, Unset):
            ins_emp_id_liab = UNSET
        else:
            ins_emp_id_liab = self.ins_emp_id_liab

        ins_id_coll: int | None | Unset
        if isinstance(self.ins_id_coll, Unset):
            ins_id_coll = UNSET
        else:
            ins_id_coll = self.ins_id_coll

        ins_emp_id_coll: None | str | Unset
        if isinstance(self.ins_emp_id_coll, Unset):
            ins_emp_id_coll = UNSET
        else:
            ins_emp_id_coll = self.ins_emp_id_coll

        ins_id_comp: int | None | Unset
        if isinstance(self.ins_id_comp, Unset):
            ins_id_comp = UNSET
        else:
            ins_id_comp = self.ins_id_comp

        ins_emp_id_comp: None | str | Unset
        if isinstance(self.ins_emp_id_comp, Unset):
            ins_emp_id_comp = UNSET
        else:
            ins_emp_id_comp = self.ins_emp_id_comp

        date_pickup: str | Unset = UNSET
        if not isinstance(self.date_pickup, Unset):
            date_pickup = self.date_pickup.isoformat()

        date_return: str | Unset = UNSET
        if not isinstance(self.date_return, Unset):
            date_return = self.date_return.isoformat()

        dep_reqd = self.dep_reqd

        unused_dep_refund = self.unused_dep_refund

        refund_receiver: None | str | Unset
        if isinstance(self.refund_receiver, Unset):
            refund_receiver = UNSET
        else:
            refund_receiver = self.refund_receiver

        emp_id_rev: None | str | Unset
        if isinstance(self.emp_id_rev, Unset):
            emp_id_rev = UNSET
        else:
            emp_id_rev = self.emp_id_rev

        trm_id: None | str | Unset
        if isinstance(self.trm_id, Unset):
            trm_id = UNSET
        else:
            trm_id = self.trm_id

        freq_trm_id: None | str | Unset
        if isinstance(self.freq_trm_id, Unset):
            freq_trm_id = UNSET
        else:
            freq_trm_id = self.freq_trm_id

        tax_id: None | str | Unset
        if isinstance(self.tax_id, Unset):
            tax_id = UNSET
        else:
            tax_id = self.tax_id

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        emp_id_spn: None | str | Unset
        if isinstance(self.emp_id_spn, Unset):
            emp_id_spn = UNSET
        else:
            emp_id_spn = self.emp_id_spn

        count_items = self.count_items

        max_prd = self.max_prd

        next_prd = self.next_prd

        amt_cost = self.amt_cost

        amt_subtotal = self.amt_subtotal

        amt_tax_1 = self.amt_tax_1

        amt_tax_2 = self.amt_tax_2

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_prev: str | Unset = UNSET
        if not isinstance(self.date_prev, Unset):
            date_prev = self.date_prev.isoformat()

        date_next: str | Unset = UNSET
        if not isinstance(self.date_next, Unset):
            date_next = self.date_next.isoformat()

        status = self.status

        vh_typ_id: None | str | Unset
        if isinstance(self.vh_typ_id, Unset):
            vh_typ_id = UNSET
        else:
            vh_typ_id = self.vh_typ_id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if con_typ_id is not UNSET:
            field_dict["ConTypId"] = con_typ_id
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if cus_name is not UNSET:
            field_dict["CusName"] = cus_name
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
        if cus_phone is not UNSET:
            field_dict["CusPhone"] = cus_phone
        if cus_pur_nbr is not UNSET:
            field_dict["CusPurNbr"] = cus_pur_nbr
        if email is not UNSET:
            field_dict["Email"] = email
        if bill_cus_id is not UNSET:
            field_dict["BillCusId"] = bill_cus_id
        if bill_cus_name is not UNSET:
            field_dict["BillCusName"] = bill_cus_name
        if drv_id is not UNSET:
            field_dict["DrvId"] = drv_id
        if ins_id_liab is not UNSET:
            field_dict["InsIdLiab"] = ins_id_liab
        if ins_emp_id_liab is not UNSET:
            field_dict["InsEmpIdLiab"] = ins_emp_id_liab
        if ins_id_coll is not UNSET:
            field_dict["InsIdColl"] = ins_id_coll
        if ins_emp_id_coll is not UNSET:
            field_dict["InsEmpIdColl"] = ins_emp_id_coll
        if ins_id_comp is not UNSET:
            field_dict["InsIdComp"] = ins_id_comp
        if ins_emp_id_comp is not UNSET:
            field_dict["InsEmpIdComp"] = ins_emp_id_comp
        if date_pickup is not UNSET:
            field_dict["DatePickup"] = date_pickup
        if date_return is not UNSET:
            field_dict["DateReturn"] = date_return
        if dep_reqd is not UNSET:
            field_dict["DepReqd"] = dep_reqd
        if unused_dep_refund is not UNSET:
            field_dict["UnusedDepRefund"] = unused_dep_refund
        if refund_receiver is not UNSET:
            field_dict["RefundReceiver"] = refund_receiver
        if emp_id_rev is not UNSET:
            field_dict["EmpIdRev"] = emp_id_rev
        if trm_id is not UNSET:
            field_dict["TrmId"] = trm_id
        if freq_trm_id is not UNSET:
            field_dict["FreqTrmId"] = freq_trm_id
        if tax_id is not UNSET:
            field_dict["TaxId"] = tax_id
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if emp_id_spn is not UNSET:
            field_dict["EmpIdSpn"] = emp_id_spn
        if count_items is not UNSET:
            field_dict["CountItems"] = count_items
        if max_prd is not UNSET:
            field_dict["MaxPrd"] = max_prd
        if next_prd is not UNSET:
            field_dict["NextPrd"] = next_prd
        if amt_cost is not UNSET:
            field_dict["AmtCost"] = amt_cost
        if amt_subtotal is not UNSET:
            field_dict["AmtSubtotal"] = amt_subtotal
        if amt_tax_1 is not UNSET:
            field_dict["AmtTax1"] = amt_tax_1
        if amt_tax_2 is not UNSET:
            field_dict["AmtTax2"] = amt_tax_2
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_prev is not UNSET:
            field_dict["DatePrev"] = date_prev
        if date_next is not UNSET:
            field_dict["DateNext"] = date_next
        if status is not UNSET:
            field_dict["Status"] = status
        if vh_typ_id is not UNSET:
            field_dict["VhTypId"] = vh_typ_id
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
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

        def _parse_con_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        con_typ_id = _parse_con_typ_id(d.pop("ConTypId", UNSET))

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

        def _parse_cus_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_phone = _parse_cus_phone(d.pop("CusPhone", UNSET))

        def _parse_cus_pur_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_pur_nbr = _parse_cus_pur_nbr(d.pop("CusPurNbr", UNSET))

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("Email", UNSET))

        def _parse_bill_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_cus_id = _parse_bill_cus_id(d.pop("BillCusId", UNSET))

        def _parse_bill_cus_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_cus_name = _parse_bill_cus_name(d.pop("BillCusName", UNSET))

        def _parse_drv_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        drv_id = _parse_drv_id(d.pop("DrvId", UNSET))

        def _parse_ins_id_liab(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ins_id_liab = _parse_ins_id_liab(d.pop("InsIdLiab", UNSET))

        def _parse_ins_emp_id_liab(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ins_emp_id_liab = _parse_ins_emp_id_liab(d.pop("InsEmpIdLiab", UNSET))

        def _parse_ins_id_coll(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ins_id_coll = _parse_ins_id_coll(d.pop("InsIdColl", UNSET))

        def _parse_ins_emp_id_coll(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ins_emp_id_coll = _parse_ins_emp_id_coll(d.pop("InsEmpIdColl", UNSET))

        def _parse_ins_id_comp(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ins_id_comp = _parse_ins_id_comp(d.pop("InsIdComp", UNSET))

        def _parse_ins_emp_id_comp(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ins_emp_id_comp = _parse_ins_emp_id_comp(d.pop("InsEmpIdComp", UNSET))

        _date_pickup = d.pop("DatePickup", UNSET)
        date_pickup: datetime.datetime | Unset
        if isinstance(_date_pickup, Unset):
            date_pickup = UNSET
        else:
            date_pickup = isoparse(_date_pickup)

        _date_return = d.pop("DateReturn", UNSET)
        date_return: datetime.datetime | Unset
        if isinstance(_date_return, Unset):
            date_return = UNSET
        else:
            date_return = isoparse(_date_return)

        dep_reqd = d.pop("DepReqd", UNSET)

        unused_dep_refund = d.pop("UnusedDepRefund", UNSET)

        def _parse_refund_receiver(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        refund_receiver = _parse_refund_receiver(d.pop("RefundReceiver", UNSET))

        def _parse_emp_id_rev(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_rev = _parse_emp_id_rev(d.pop("EmpIdRev", UNSET))

        def _parse_trm_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trm_id = _parse_trm_id(d.pop("TrmId", UNSET))

        def _parse_freq_trm_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        freq_trm_id = _parse_freq_trm_id(d.pop("FreqTrmId", UNSET))

        def _parse_tax_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_id = _parse_tax_id(d.pop("TaxId", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_emp_id_spn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_spn = _parse_emp_id_spn(d.pop("EmpIdSpn", UNSET))

        count_items = d.pop("CountItems", UNSET)

        max_prd = d.pop("MaxPrd", UNSET)

        next_prd = d.pop("NextPrd", UNSET)

        amt_cost = d.pop("AmtCost", UNSET)

        amt_subtotal = d.pop("AmtSubtotal", UNSET)

        amt_tax_1 = d.pop("AmtTax1", UNSET)

        amt_tax_2 = d.pop("AmtTax2", UNSET)

        _date_create = d.pop("DateCreate", UNSET)
        date_create: datetime.datetime | Unset
        if isinstance(_date_create, Unset):
            date_create = UNSET
        else:
            date_create = isoparse(_date_create)

        _date_prev = d.pop("DatePrev", UNSET)
        date_prev: datetime.datetime | Unset
        if isinstance(_date_prev, Unset):
            date_prev = UNSET
        else:
            date_prev = isoparse(_date_prev)

        _date_next = d.pop("DateNext", UNSET)
        date_next: datetime.datetime | Unset
        if isinstance(_date_next, Unset):
            date_next = UNSET
        else:
            date_next = isoparse(_date_next)

        status = d.pop("Status", UNSET)

        def _parse_vh_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vh_typ_id = _parse_vh_typ_id(d.pop("VhTypId", UNSET))

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        lrcon = cls(
            id=id,
            con_typ_id=con_typ_id,
            cus_id=cus_id,
            cus_name=cus_name,
            cus_addr_1=cus_addr_1,
            cus_addr_2=cus_addr_2,
            cus_city=cus_city,
            cus_county=cus_county,
            cus_state=cus_state,
            cus_post=cus_post,
            cus_phone=cus_phone,
            cus_pur_nbr=cus_pur_nbr,
            email=email,
            bill_cus_id=bill_cus_id,
            bill_cus_name=bill_cus_name,
            drv_id=drv_id,
            ins_id_liab=ins_id_liab,
            ins_emp_id_liab=ins_emp_id_liab,
            ins_id_coll=ins_id_coll,
            ins_emp_id_coll=ins_emp_id_coll,
            ins_id_comp=ins_id_comp,
            ins_emp_id_comp=ins_emp_id_comp,
            date_pickup=date_pickup,
            date_return=date_return,
            dep_reqd=dep_reqd,
            unused_dep_refund=unused_dep_refund,
            refund_receiver=refund_receiver,
            emp_id_rev=emp_id_rev,
            trm_id=trm_id,
            freq_trm_id=freq_trm_id,
            tax_id=tax_id,
            emp_id=emp_id,
            emp_id_spn=emp_id_spn,
            count_items=count_items,
            max_prd=max_prd,
            next_prd=next_prd,
            amt_cost=amt_cost,
            amt_subtotal=amt_subtotal,
            amt_tax_1=amt_tax_1,
            amt_tax_2=amt_tax_2,
            date_create=date_create,
            date_prev=date_prev,
            date_next=date_next,
            status=status,
            vh_typ_id=vh_typ_id,
            brn_id=brn_id,
            ts=ts,
        )

        return lrcon
