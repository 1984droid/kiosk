from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTREBSLS")


@_attrs_define
class PTREBSLS:
    itm_id: int | Unset = UNSET
    reb_id: int | Unset = UNSET
    des: None | str | Unset = UNSET
    ref: None | str | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    src_id: None | str | Unset = UNSET
    cla_id: None | str | Unset = UNSET
    ven_id: None | str | Unset = UNSET
    ven_prt_id: None | str | Unset = UNSET
    qty_ship: float | Unset = UNSET
    amt_cost_src: float | Unset = UNSET
    sls_id: None | str | Unset = UNSET
    bill_cus_id: None | str | Unset = UNSET
    emp_id_spn: None | str | Unset = UNSET
    date_invoice: datetime.datetime | Unset = UNSET
    amt_rebate: float | Unset = UNSET
    amt_extended: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        itm_id = self.itm_id

        reb_id = self.reb_id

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

        ven_id: None | str | Unset
        if isinstance(self.ven_id, Unset):
            ven_id = UNSET
        else:
            ven_id = self.ven_id

        ven_prt_id: None | str | Unset
        if isinstance(self.ven_prt_id, Unset):
            ven_prt_id = UNSET
        else:
            ven_prt_id = self.ven_prt_id

        qty_ship = self.qty_ship

        amt_cost_src = self.amt_cost_src

        sls_id: None | str | Unset
        if isinstance(self.sls_id, Unset):
            sls_id = UNSET
        else:
            sls_id = self.sls_id

        bill_cus_id: None | str | Unset
        if isinstance(self.bill_cus_id, Unset):
            bill_cus_id = UNSET
        else:
            bill_cus_id = self.bill_cus_id

        emp_id_spn: None | str | Unset
        if isinstance(self.emp_id_spn, Unset):
            emp_id_spn = UNSET
        else:
            emp_id_spn = self.emp_id_spn

        date_invoice: str | Unset = UNSET
        if not isinstance(self.date_invoice, Unset):
            date_invoice = self.date_invoice.isoformat()

        amt_rebate = self.amt_rebate

        amt_extended = self.amt_extended

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if itm_id is not UNSET:
            field_dict["ItmId"] = itm_id
        if reb_id is not UNSET:
            field_dict["RebId"] = reb_id
        if des is not UNSET:
            field_dict["Des"] = des
        if ref is not UNSET:
            field_dict["Ref"] = ref
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if src_id is not UNSET:
            field_dict["SrcId"] = src_id
        if cla_id is not UNSET:
            field_dict["ClaId"] = cla_id
        if ven_id is not UNSET:
            field_dict["VenId"] = ven_id
        if ven_prt_id is not UNSET:
            field_dict["VenPrtId"] = ven_prt_id
        if qty_ship is not UNSET:
            field_dict["QtyShip"] = qty_ship
        if amt_cost_src is not UNSET:
            field_dict["AmtCostSrc"] = amt_cost_src
        if sls_id is not UNSET:
            field_dict["SlsId"] = sls_id
        if bill_cus_id is not UNSET:
            field_dict["BillCusId"] = bill_cus_id
        if emp_id_spn is not UNSET:
            field_dict["EmpIdSpn"] = emp_id_spn
        if date_invoice is not UNSET:
            field_dict["DateInvoice"] = date_invoice
        if amt_rebate is not UNSET:
            field_dict["AmtRebate"] = amt_rebate
        if amt_extended is not UNSET:
            field_dict["AmtExtended"] = amt_extended

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        itm_id = d.pop("ItmId", UNSET)

        reb_id = d.pop("RebId", UNSET)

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

        def _parse_ven_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_id = _parse_ven_id(d.pop("VenId", UNSET))

        def _parse_ven_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_prt_id = _parse_ven_prt_id(d.pop("VenPrtId", UNSET))

        qty_ship = d.pop("QtyShip", UNSET)

        amt_cost_src = d.pop("AmtCostSrc", UNSET)

        def _parse_sls_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_id = _parse_sls_id(d.pop("SlsId", UNSET))

        def _parse_bill_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_cus_id = _parse_bill_cus_id(d.pop("BillCusId", UNSET))

        def _parse_emp_id_spn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_spn = _parse_emp_id_spn(d.pop("EmpIdSpn", UNSET))

        _date_invoice = d.pop("DateInvoice", UNSET)
        date_invoice: datetime.datetime | Unset
        if isinstance(_date_invoice, Unset):
            date_invoice = UNSET
        else:
            date_invoice = isoparse(_date_invoice)

        amt_rebate = d.pop("AmtRebate", UNSET)

        amt_extended = d.pop("AmtExtended", UNSET)

        ptrebsls = cls(
            itm_id=itm_id,
            reb_id=reb_id,
            des=des,
            ref=ref,
            brn_id=brn_id,
            src_id=src_id,
            cla_id=cla_id,
            ven_id=ven_id,
            ven_prt_id=ven_prt_id,
            qty_ship=qty_ship,
            amt_cost_src=amt_cost_src,
            sls_id=sls_id,
            bill_cus_id=bill_cus_id,
            emp_id_spn=emp_id_spn,
            date_invoice=date_invoice,
            amt_rebate=amt_rebate,
            amt_extended=amt_extended,
        )

        return ptrebsls
