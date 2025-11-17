from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="SVPUR")


@_attrs_define
class SVPUR:
    id: None | str | Unset = UNSET
    pur_typ_id: None | str | Unset = UNSET
    ven_id: None | str | Unset = UNSET
    ven_name: None | str | Unset = UNSET
    bill_ven_id: None | str | Unset = UNSET
    bill_ven_name: None | str | Unset = UNSET
    trm_id: None | str | Unset = UNSET
    count_items: int | Unset = UNSET
    amt_subtotal: float | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    vin: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    shp_id: None | str | Unset = UNSET
    fob: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    date_order: datetime.datetime | Unset = UNSET
    date_expect: datetime.datetime | Unset = UNSET
    je_id: int | Unset = UNSET
    posted: int | Unset = UNSET
    date_receive: datetime.datetime | None | Unset = UNSET
    receive_emp_id: None | str | Unset = UNSET
    receive_ref: None | str | Unset = UNSET
    receive_pur_id: None | str | Unset = UNSET
    date_due: datetime.datetime | Unset = UNSET
    date_disc: datetime.datetime | Unset = UNSET
    amt_disc: float | Unset = UNSET
    status: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        pur_typ_id: None | str | Unset
        if isinstance(self.pur_typ_id, Unset):
            pur_typ_id = UNSET
        else:
            pur_typ_id = self.pur_typ_id

        ven_id: None | str | Unset
        if isinstance(self.ven_id, Unset):
            ven_id = UNSET
        else:
            ven_id = self.ven_id

        ven_name: None | str | Unset
        if isinstance(self.ven_name, Unset):
            ven_name = UNSET
        else:
            ven_name = self.ven_name

        bill_ven_id: None | str | Unset
        if isinstance(self.bill_ven_id, Unset):
            bill_ven_id = UNSET
        else:
            bill_ven_id = self.bill_ven_id

        bill_ven_name: None | str | Unset
        if isinstance(self.bill_ven_name, Unset):
            bill_ven_name = UNSET
        else:
            bill_ven_name = self.bill_ven_name

        trm_id: None | str | Unset
        if isinstance(self.trm_id, Unset):
            trm_id = UNSET
        else:
            trm_id = self.trm_id

        count_items = self.count_items

        amt_subtotal = self.amt_subtotal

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

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        shp_id: None | str | Unset
        if isinstance(self.shp_id, Unset):
            shp_id = UNSET
        else:
            shp_id = self.shp_id

        fob: None | str | Unset
        if isinstance(self.fob, Unset):
            fob = UNSET
        else:
            fob = self.fob

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        date_order: str | Unset = UNSET
        if not isinstance(self.date_order, Unset):
            date_order = self.date_order.isoformat()

        date_expect: str | Unset = UNSET
        if not isinstance(self.date_expect, Unset):
            date_expect = self.date_expect.isoformat()

        je_id = self.je_id

        posted = self.posted

        date_receive: None | str | Unset
        if isinstance(self.date_receive, Unset):
            date_receive = UNSET
        elif isinstance(self.date_receive, datetime.datetime):
            date_receive = self.date_receive.isoformat()
        else:
            date_receive = self.date_receive

        receive_emp_id: None | str | Unset
        if isinstance(self.receive_emp_id, Unset):
            receive_emp_id = UNSET
        else:
            receive_emp_id = self.receive_emp_id

        receive_ref: None | str | Unset
        if isinstance(self.receive_ref, Unset):
            receive_ref = UNSET
        else:
            receive_ref = self.receive_ref

        receive_pur_id: None | str | Unset
        if isinstance(self.receive_pur_id, Unset):
            receive_pur_id = UNSET
        else:
            receive_pur_id = self.receive_pur_id

        date_due: str | Unset = UNSET
        if not isinstance(self.date_due, Unset):
            date_due = self.date_due.isoformat()

        date_disc: str | Unset = UNSET
        if not isinstance(self.date_disc, Unset):
            date_disc = self.date_disc.isoformat()

        amt_disc = self.amt_disc

        status = self.status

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
        if pur_typ_id is not UNSET:
            field_dict["PurTypId"] = pur_typ_id
        if ven_id is not UNSET:
            field_dict["VenId"] = ven_id
        if ven_name is not UNSET:
            field_dict["VenName"] = ven_name
        if bill_ven_id is not UNSET:
            field_dict["BillVenId"] = bill_ven_id
        if bill_ven_name is not UNSET:
            field_dict["BillVenName"] = bill_ven_name
        if trm_id is not UNSET:
            field_dict["TrmId"] = trm_id
        if count_items is not UNSET:
            field_dict["CountItems"] = count_items
        if amt_subtotal is not UNSET:
            field_dict["AmtSubtotal"] = amt_subtotal
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if vin is not UNSET:
            field_dict["Vin"] = vin
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if shp_id is not UNSET:
            field_dict["ShpId"] = shp_id
        if fob is not UNSET:
            field_dict["FOB"] = fob
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if date_order is not UNSET:
            field_dict["DateOrder"] = date_order
        if date_expect is not UNSET:
            field_dict["DateExpect"] = date_expect
        if je_id is not UNSET:
            field_dict["JeId"] = je_id
        if posted is not UNSET:
            field_dict["Posted"] = posted
        if date_receive is not UNSET:
            field_dict["DateReceive"] = date_receive
        if receive_emp_id is not UNSET:
            field_dict["ReceiveEmpId"] = receive_emp_id
        if receive_ref is not UNSET:
            field_dict["ReceiveRef"] = receive_ref
        if receive_pur_id is not UNSET:
            field_dict["ReceivePurId"] = receive_pur_id
        if date_due is not UNSET:
            field_dict["DateDue"] = date_due
        if date_disc is not UNSET:
            field_dict["DateDisc"] = date_disc
        if amt_disc is not UNSET:
            field_dict["AmtDisc"] = amt_disc
        if status is not UNSET:
            field_dict["Status"] = status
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

        def _parse_pur_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pur_typ_id = _parse_pur_typ_id(d.pop("PurTypId", UNSET))

        def _parse_ven_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_id = _parse_ven_id(d.pop("VenId", UNSET))

        def _parse_ven_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_name = _parse_ven_name(d.pop("VenName", UNSET))

        def _parse_bill_ven_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_ven_id = _parse_bill_ven_id(d.pop("BillVenId", UNSET))

        def _parse_bill_ven_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_ven_name = _parse_bill_ven_name(d.pop("BillVenName", UNSET))

        def _parse_trm_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trm_id = _parse_trm_id(d.pop("TrmId", UNSET))

        count_items = d.pop("CountItems", UNSET)

        amt_subtotal = d.pop("AmtSubtotal", UNSET)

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

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_shp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shp_id = _parse_shp_id(d.pop("ShpId", UNSET))

        def _parse_fob(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fob = _parse_fob(d.pop("FOB", UNSET))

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

        _date_order = d.pop("DateOrder", UNSET)
        date_order: datetime.datetime | Unset
        if isinstance(_date_order, Unset):
            date_order = UNSET
        else:
            date_order = isoparse(_date_order)

        _date_expect = d.pop("DateExpect", UNSET)
        date_expect: datetime.datetime | Unset
        if isinstance(_date_expect, Unset):
            date_expect = UNSET
        else:
            date_expect = isoparse(_date_expect)

        je_id = d.pop("JeId", UNSET)

        posted = d.pop("Posted", UNSET)

        def _parse_date_receive(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_receive_type_0 = isoparse(data)

                return date_receive_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_receive = _parse_date_receive(d.pop("DateReceive", UNSET))

        def _parse_receive_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receive_emp_id = _parse_receive_emp_id(d.pop("ReceiveEmpId", UNSET))

        def _parse_receive_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receive_ref = _parse_receive_ref(d.pop("ReceiveRef", UNSET))

        def _parse_receive_pur_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receive_pur_id = _parse_receive_pur_id(d.pop("ReceivePurId", UNSET))

        _date_due = d.pop("DateDue", UNSET)
        date_due: datetime.datetime | Unset
        if isinstance(_date_due, Unset):
            date_due = UNSET
        else:
            date_due = isoparse(_date_due)

        _date_disc = d.pop("DateDisc", UNSET)
        date_disc: datetime.datetime | Unset
        if isinstance(_date_disc, Unset):
            date_disc = UNSET
        else:
            date_disc = isoparse(_date_disc)

        amt_disc = d.pop("AmtDisc", UNSET)

        status = d.pop("Status", UNSET)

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

        svpur = cls(
            id=id,
            pur_typ_id=pur_typ_id,
            ven_id=ven_id,
            ven_name=ven_name,
            bill_ven_id=bill_ven_id,
            bill_ven_name=bill_ven_name,
            trm_id=trm_id,
            count_items=count_items,
            amt_subtotal=amt_subtotal,
            unt_id=unt_id,
            vin=vin,
            emp_id=emp_id,
            shp_id=shp_id,
            fob=fob,
            date_create=date_create,
            date_update=date_update,
            date_order=date_order,
            date_expect=date_expect,
            je_id=je_id,
            posted=posted,
            date_receive=date_receive,
            receive_emp_id=receive_emp_id,
            receive_ref=receive_ref,
            receive_pur_id=receive_pur_id,
            date_due=date_due,
            date_disc=date_disc,
            amt_disc=amt_disc,
            status=status,
            brn_id=brn_id,
            ts=ts,
        )

        return svpur
