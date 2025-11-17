from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSAPIAMAMORTIZEDEXPENSES")


@_attrs_define
class PSAPIAMAMORTIZEDEXPENSES:
    id: int | Unset = UNSET
    rcr_id: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    months: int | None | Unset = UNSET
    total_amount: float | None | Unset = UNSET
    term: None | str | Unset = UNSET
    date_start: datetime.datetime | None | Unset = UNSET
    date_prev: datetime.datetime | None | Unset = UNSET
    date_next: datetime.datetime | None | Unset = UNSET
    date_expire: datetime.datetime | None | Unset = UNSET
    count: int | None | Unset = UNSET
    inactive: int | Unset = UNSET
    mca_id_credit: None | str | Unset = UNSET
    mca_id: None | str | Unset = UNSET
    type_: None | str | Unset = UNSET
    amt_db: float | None | Unset = UNSET
    amt_cr: float | None | Unset = UNSET
    ctrl: None | str | Unset = UNSET
    je_ref: None | str | Unset = UNSET
    vendor_id: None | str | Unset = UNSET
    vendor_name: None | str | Unset = UNSET
    je_xref: None | str | Unset = UNSET
    unit_id: None | str | Unset = UNSET
    fleet_id: None | str | Unset = UNSET
    branch: None | str | Unset = UNSET
    asset_typ: int | None | Unset = UNSET
    acrcritm_itm_id: int | None | Unset = UNSET
    ps_am_acrcritm_itm_id: int | None | Unset = UNSET
    acrcr_ts: None | str | Unset = UNSET
    acrcritm_ts: None | str | Unset = UNSET
    ps_am_acrcritm_ts: None | str | Unset = UNSET
    acrcr_date_create: datetime.datetime | None | Unset = UNSET
    ps_am_acrcitm_date_create: datetime.datetime | None | Unset = UNSET
    acrcr_date_update: datetime.datetime | None | Unset = UNSET
    ps_am_acrcitm_date_update: datetime.datetime | None | Unset = UNSET
    posted: int | Unset = UNSET
    je_id: int | None | Unset = UNSET
    acrcr_date_start: datetime.datetime | None | Unset = UNSET
    acrcr_date_prev: datetime.datetime | None | Unset = UNSET
    acrcr_date_next: datetime.datetime | None | Unset = UNSET
    acrcr_date_expire: datetime.datetime | None | Unset = UNSET
    acrcr_months: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        rcr_id: None | str | Unset
        if isinstance(self.rcr_id, Unset):
            rcr_id = UNSET
        else:
            rcr_id = self.rcr_id

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        months: int | None | Unset
        if isinstance(self.months, Unset):
            months = UNSET
        else:
            months = self.months

        total_amount: float | None | Unset
        if isinstance(self.total_amount, Unset):
            total_amount = UNSET
        else:
            total_amount = self.total_amount

        term: None | str | Unset
        if isinstance(self.term, Unset):
            term = UNSET
        else:
            term = self.term

        date_start: None | str | Unset
        if isinstance(self.date_start, Unset):
            date_start = UNSET
        elif isinstance(self.date_start, datetime.datetime):
            date_start = self.date_start.isoformat()
        else:
            date_start = self.date_start

        date_prev: None | str | Unset
        if isinstance(self.date_prev, Unset):
            date_prev = UNSET
        elif isinstance(self.date_prev, datetime.datetime):
            date_prev = self.date_prev.isoformat()
        else:
            date_prev = self.date_prev

        date_next: None | str | Unset
        if isinstance(self.date_next, Unset):
            date_next = UNSET
        elif isinstance(self.date_next, datetime.datetime):
            date_next = self.date_next.isoformat()
        else:
            date_next = self.date_next

        date_expire: None | str | Unset
        if isinstance(self.date_expire, Unset):
            date_expire = UNSET
        elif isinstance(self.date_expire, datetime.datetime):
            date_expire = self.date_expire.isoformat()
        else:
            date_expire = self.date_expire

        count: int | None | Unset
        if isinstance(self.count, Unset):
            count = UNSET
        else:
            count = self.count

        inactive = self.inactive

        mca_id_credit: None | str | Unset
        if isinstance(self.mca_id_credit, Unset):
            mca_id_credit = UNSET
        else:
            mca_id_credit = self.mca_id_credit

        mca_id: None | str | Unset
        if isinstance(self.mca_id, Unset):
            mca_id = UNSET
        else:
            mca_id = self.mca_id

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        amt_db: float | None | Unset
        if isinstance(self.amt_db, Unset):
            amt_db = UNSET
        else:
            amt_db = self.amt_db

        amt_cr: float | None | Unset
        if isinstance(self.amt_cr, Unset):
            amt_cr = UNSET
        else:
            amt_cr = self.amt_cr

        ctrl: None | str | Unset
        if isinstance(self.ctrl, Unset):
            ctrl = UNSET
        else:
            ctrl = self.ctrl

        je_ref: None | str | Unset
        if isinstance(self.je_ref, Unset):
            je_ref = UNSET
        else:
            je_ref = self.je_ref

        vendor_id: None | str | Unset
        if isinstance(self.vendor_id, Unset):
            vendor_id = UNSET
        else:
            vendor_id = self.vendor_id

        vendor_name: None | str | Unset
        if isinstance(self.vendor_name, Unset):
            vendor_name = UNSET
        else:
            vendor_name = self.vendor_name

        je_xref: None | str | Unset
        if isinstance(self.je_xref, Unset):
            je_xref = UNSET
        else:
            je_xref = self.je_xref

        unit_id: None | str | Unset
        if isinstance(self.unit_id, Unset):
            unit_id = UNSET
        else:
            unit_id = self.unit_id

        fleet_id: None | str | Unset
        if isinstance(self.fleet_id, Unset):
            fleet_id = UNSET
        else:
            fleet_id = self.fleet_id

        branch: None | str | Unset
        if isinstance(self.branch, Unset):
            branch = UNSET
        else:
            branch = self.branch

        asset_typ: int | None | Unset
        if isinstance(self.asset_typ, Unset):
            asset_typ = UNSET
        else:
            asset_typ = self.asset_typ

        acrcritm_itm_id: int | None | Unset
        if isinstance(self.acrcritm_itm_id, Unset):
            acrcritm_itm_id = UNSET
        else:
            acrcritm_itm_id = self.acrcritm_itm_id

        ps_am_acrcritm_itm_id: int | None | Unset
        if isinstance(self.ps_am_acrcritm_itm_id, Unset):
            ps_am_acrcritm_itm_id = UNSET
        else:
            ps_am_acrcritm_itm_id = self.ps_am_acrcritm_itm_id

        acrcr_ts: None | str | Unset
        if isinstance(self.acrcr_ts, Unset):
            acrcr_ts = UNSET
        else:
            acrcr_ts = self.acrcr_ts

        acrcritm_ts: None | str | Unset
        if isinstance(self.acrcritm_ts, Unset):
            acrcritm_ts = UNSET
        else:
            acrcritm_ts = self.acrcritm_ts

        ps_am_acrcritm_ts: None | str | Unset
        if isinstance(self.ps_am_acrcritm_ts, Unset):
            ps_am_acrcritm_ts = UNSET
        else:
            ps_am_acrcritm_ts = self.ps_am_acrcritm_ts

        acrcr_date_create: None | str | Unset
        if isinstance(self.acrcr_date_create, Unset):
            acrcr_date_create = UNSET
        elif isinstance(self.acrcr_date_create, datetime.datetime):
            acrcr_date_create = self.acrcr_date_create.isoformat()
        else:
            acrcr_date_create = self.acrcr_date_create

        ps_am_acrcitm_date_create: None | str | Unset
        if isinstance(self.ps_am_acrcitm_date_create, Unset):
            ps_am_acrcitm_date_create = UNSET
        elif isinstance(self.ps_am_acrcitm_date_create, datetime.datetime):
            ps_am_acrcitm_date_create = self.ps_am_acrcitm_date_create.isoformat()
        else:
            ps_am_acrcitm_date_create = self.ps_am_acrcitm_date_create

        acrcr_date_update: None | str | Unset
        if isinstance(self.acrcr_date_update, Unset):
            acrcr_date_update = UNSET
        elif isinstance(self.acrcr_date_update, datetime.datetime):
            acrcr_date_update = self.acrcr_date_update.isoformat()
        else:
            acrcr_date_update = self.acrcr_date_update

        ps_am_acrcitm_date_update: None | str | Unset
        if isinstance(self.ps_am_acrcitm_date_update, Unset):
            ps_am_acrcitm_date_update = UNSET
        elif isinstance(self.ps_am_acrcitm_date_update, datetime.datetime):
            ps_am_acrcitm_date_update = self.ps_am_acrcitm_date_update.isoformat()
        else:
            ps_am_acrcitm_date_update = self.ps_am_acrcitm_date_update

        posted = self.posted

        je_id: int | None | Unset
        if isinstance(self.je_id, Unset):
            je_id = UNSET
        else:
            je_id = self.je_id

        acrcr_date_start: None | str | Unset
        if isinstance(self.acrcr_date_start, Unset):
            acrcr_date_start = UNSET
        elif isinstance(self.acrcr_date_start, datetime.datetime):
            acrcr_date_start = self.acrcr_date_start.isoformat()
        else:
            acrcr_date_start = self.acrcr_date_start

        acrcr_date_prev: None | str | Unset
        if isinstance(self.acrcr_date_prev, Unset):
            acrcr_date_prev = UNSET
        elif isinstance(self.acrcr_date_prev, datetime.datetime):
            acrcr_date_prev = self.acrcr_date_prev.isoformat()
        else:
            acrcr_date_prev = self.acrcr_date_prev

        acrcr_date_next: None | str | Unset
        if isinstance(self.acrcr_date_next, Unset):
            acrcr_date_next = UNSET
        elif isinstance(self.acrcr_date_next, datetime.datetime):
            acrcr_date_next = self.acrcr_date_next.isoformat()
        else:
            acrcr_date_next = self.acrcr_date_next

        acrcr_date_expire: None | str | Unset
        if isinstance(self.acrcr_date_expire, Unset):
            acrcr_date_expire = UNSET
        elif isinstance(self.acrcr_date_expire, datetime.datetime):
            acrcr_date_expire = self.acrcr_date_expire.isoformat()
        else:
            acrcr_date_expire = self.acrcr_date_expire

        acrcr_months: int | None | Unset
        if isinstance(self.acrcr_months, Unset):
            acrcr_months = UNSET
        else:
            acrcr_months = self.acrcr_months

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if rcr_id is not UNSET:
            field_dict["RcrId"] = rcr_id
        if description is not UNSET:
            field_dict["Description"] = description
        if months is not UNSET:
            field_dict["Months"] = months
        if total_amount is not UNSET:
            field_dict["TotalAmount"] = total_amount
        if term is not UNSET:
            field_dict["Term"] = term
        if date_start is not UNSET:
            field_dict["DateStart"] = date_start
        if date_prev is not UNSET:
            field_dict["DatePrev"] = date_prev
        if date_next is not UNSET:
            field_dict["DateNext"] = date_next
        if date_expire is not UNSET:
            field_dict["DateExpire"] = date_expire
        if count is not UNSET:
            field_dict["Count"] = count
        if inactive is not UNSET:
            field_dict["Inactive"] = inactive
        if mca_id_credit is not UNSET:
            field_dict["McaIdCredit"] = mca_id_credit
        if mca_id is not UNSET:
            field_dict["McaId"] = mca_id
        if type_ is not UNSET:
            field_dict["Type"] = type_
        if amt_db is not UNSET:
            field_dict["AmtDb"] = amt_db
        if amt_cr is not UNSET:
            field_dict["AmtCr"] = amt_cr
        if ctrl is not UNSET:
            field_dict["Ctrl"] = ctrl
        if je_ref is not UNSET:
            field_dict["JeRef"] = je_ref
        if vendor_id is not UNSET:
            field_dict["VendorId"] = vendor_id
        if vendor_name is not UNSET:
            field_dict["VendorName"] = vendor_name
        if je_xref is not UNSET:
            field_dict["JeXref"] = je_xref
        if unit_id is not UNSET:
            field_dict["UnitId"] = unit_id
        if fleet_id is not UNSET:
            field_dict["FleetId"] = fleet_id
        if branch is not UNSET:
            field_dict["Branch"] = branch
        if asset_typ is not UNSET:
            field_dict["AssetTyp"] = asset_typ
        if acrcritm_itm_id is not UNSET:
            field_dict["ACRCRITM_ItmId"] = acrcritm_itm_id
        if ps_am_acrcritm_itm_id is not UNSET:
            field_dict["PS_AM_ACRCRITM_ItmId"] = ps_am_acrcritm_itm_id
        if acrcr_ts is not UNSET:
            field_dict["ACRCR_TS"] = acrcr_ts
        if acrcritm_ts is not UNSET:
            field_dict["ACRCRITM_TS"] = acrcritm_ts
        if ps_am_acrcritm_ts is not UNSET:
            field_dict["PS_AM_ACRCRITM_TS"] = ps_am_acrcritm_ts
        if acrcr_date_create is not UNSET:
            field_dict["ACRCR_DateCreate"] = acrcr_date_create
        if ps_am_acrcitm_date_create is not UNSET:
            field_dict["PS_AM_ACRCITM_DateCreate"] = ps_am_acrcitm_date_create
        if acrcr_date_update is not UNSET:
            field_dict["ACRCR_DateUpdate"] = acrcr_date_update
        if ps_am_acrcitm_date_update is not UNSET:
            field_dict["PS_AM_ACRCITM_DateUpdate"] = ps_am_acrcitm_date_update
        if posted is not UNSET:
            field_dict["Posted"] = posted
        if je_id is not UNSET:
            field_dict["JeId"] = je_id
        if acrcr_date_start is not UNSET:
            field_dict["ACRCR_DateStart"] = acrcr_date_start
        if acrcr_date_prev is not UNSET:
            field_dict["ACRCR_DatePrev"] = acrcr_date_prev
        if acrcr_date_next is not UNSET:
            field_dict["ACRCR_DateNext"] = acrcr_date_next
        if acrcr_date_expire is not UNSET:
            field_dict["ACRCR_DateExpire"] = acrcr_date_expire
        if acrcr_months is not UNSET:
            field_dict["ACRCR_Months"] = acrcr_months

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_rcr_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rcr_id = _parse_rcr_id(d.pop("RcrId", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("Description", UNSET))

        def _parse_months(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        months = _parse_months(d.pop("Months", UNSET))

        def _parse_total_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_amount = _parse_total_amount(d.pop("TotalAmount", UNSET))

        def _parse_term(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        term = _parse_term(d.pop("Term", UNSET))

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

        def _parse_date_prev(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_prev_type_0 = isoparse(data)

                return date_prev_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_prev = _parse_date_prev(d.pop("DatePrev", UNSET))

        def _parse_date_next(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_next_type_0 = isoparse(data)

                return date_next_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_next = _parse_date_next(d.pop("DateNext", UNSET))

        def _parse_date_expire(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_expire_type_0 = isoparse(data)

                return date_expire_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_expire = _parse_date_expire(d.pop("DateExpire", UNSET))

        def _parse_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        count = _parse_count(d.pop("Count", UNSET))

        inactive = d.pop("Inactive", UNSET)

        def _parse_mca_id_credit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_credit = _parse_mca_id_credit(d.pop("McaIdCredit", UNSET))

        def _parse_mca_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id = _parse_mca_id(d.pop("McaId", UNSET))

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("Type", UNSET))

        def _parse_amt_db(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_db = _parse_amt_db(d.pop("AmtDb", UNSET))

        def _parse_amt_cr(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_cr = _parse_amt_cr(d.pop("AmtCr", UNSET))

        def _parse_ctrl(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ctrl = _parse_ctrl(d.pop("Ctrl", UNSET))

        def _parse_je_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        je_ref = _parse_je_ref(d.pop("JeRef", UNSET))

        def _parse_vendor_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vendor_id = _parse_vendor_id(d.pop("VendorId", UNSET))

        def _parse_vendor_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vendor_name = _parse_vendor_name(d.pop("VendorName", UNSET))

        def _parse_je_xref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        je_xref = _parse_je_xref(d.pop("JeXref", UNSET))

        def _parse_unit_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_id = _parse_unit_id(d.pop("UnitId", UNSET))

        def _parse_fleet_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fleet_id = _parse_fleet_id(d.pop("FleetId", UNSET))

        def _parse_branch(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch = _parse_branch(d.pop("Branch", UNSET))

        def _parse_asset_typ(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        asset_typ = _parse_asset_typ(d.pop("AssetTyp", UNSET))

        def _parse_acrcritm_itm_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        acrcritm_itm_id = _parse_acrcritm_itm_id(d.pop("ACRCRITM_ItmId", UNSET))

        def _parse_ps_am_acrcritm_itm_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ps_am_acrcritm_itm_id = _parse_ps_am_acrcritm_itm_id(d.pop("PS_AM_ACRCRITM_ItmId", UNSET))

        def _parse_acrcr_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acrcr_ts = _parse_acrcr_ts(d.pop("ACRCR_TS", UNSET))

        def _parse_acrcritm_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acrcritm_ts = _parse_acrcritm_ts(d.pop("ACRCRITM_TS", UNSET))

        def _parse_ps_am_acrcritm_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ps_am_acrcritm_ts = _parse_ps_am_acrcritm_ts(d.pop("PS_AM_ACRCRITM_TS", UNSET))

        def _parse_acrcr_date_create(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                acrcr_date_create_type_0 = isoparse(data)

                return acrcr_date_create_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        acrcr_date_create = _parse_acrcr_date_create(d.pop("ACRCR_DateCreate", UNSET))

        def _parse_ps_am_acrcitm_date_create(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ps_am_acrcitm_date_create_type_0 = isoparse(data)

                return ps_am_acrcitm_date_create_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        ps_am_acrcitm_date_create = _parse_ps_am_acrcitm_date_create(d.pop("PS_AM_ACRCITM_DateCreate", UNSET))

        def _parse_acrcr_date_update(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                acrcr_date_update_type_0 = isoparse(data)

                return acrcr_date_update_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        acrcr_date_update = _parse_acrcr_date_update(d.pop("ACRCR_DateUpdate", UNSET))

        def _parse_ps_am_acrcitm_date_update(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ps_am_acrcitm_date_update_type_0 = isoparse(data)

                return ps_am_acrcitm_date_update_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        ps_am_acrcitm_date_update = _parse_ps_am_acrcitm_date_update(d.pop("PS_AM_ACRCITM_DateUpdate", UNSET))

        posted = d.pop("Posted", UNSET)

        def _parse_je_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        je_id = _parse_je_id(d.pop("JeId", UNSET))

        def _parse_acrcr_date_start(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                acrcr_date_start_type_0 = isoparse(data)

                return acrcr_date_start_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        acrcr_date_start = _parse_acrcr_date_start(d.pop("ACRCR_DateStart", UNSET))

        def _parse_acrcr_date_prev(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                acrcr_date_prev_type_0 = isoparse(data)

                return acrcr_date_prev_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        acrcr_date_prev = _parse_acrcr_date_prev(d.pop("ACRCR_DatePrev", UNSET))

        def _parse_acrcr_date_next(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                acrcr_date_next_type_0 = isoparse(data)

                return acrcr_date_next_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        acrcr_date_next = _parse_acrcr_date_next(d.pop("ACRCR_DateNext", UNSET))

        def _parse_acrcr_date_expire(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                acrcr_date_expire_type_0 = isoparse(data)

                return acrcr_date_expire_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        acrcr_date_expire = _parse_acrcr_date_expire(d.pop("ACRCR_DateExpire", UNSET))

        def _parse_acrcr_months(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        acrcr_months = _parse_acrcr_months(d.pop("ACRCR_Months", UNSET))

        psapiamamortizedexpenses = cls(
            id=id,
            rcr_id=rcr_id,
            description=description,
            months=months,
            total_amount=total_amount,
            term=term,
            date_start=date_start,
            date_prev=date_prev,
            date_next=date_next,
            date_expire=date_expire,
            count=count,
            inactive=inactive,
            mca_id_credit=mca_id_credit,
            mca_id=mca_id,
            type_=type_,
            amt_db=amt_db,
            amt_cr=amt_cr,
            ctrl=ctrl,
            je_ref=je_ref,
            vendor_id=vendor_id,
            vendor_name=vendor_name,
            je_xref=je_xref,
            unit_id=unit_id,
            fleet_id=fleet_id,
            branch=branch,
            asset_typ=asset_typ,
            acrcritm_itm_id=acrcritm_itm_id,
            ps_am_acrcritm_itm_id=ps_am_acrcritm_itm_id,
            acrcr_ts=acrcr_ts,
            acrcritm_ts=acrcritm_ts,
            ps_am_acrcritm_ts=ps_am_acrcritm_ts,
            acrcr_date_create=acrcr_date_create,
            ps_am_acrcitm_date_create=ps_am_acrcitm_date_create,
            acrcr_date_update=acrcr_date_update,
            ps_am_acrcitm_date_update=ps_am_acrcitm_date_update,
            posted=posted,
            je_id=je_id,
            acrcr_date_start=acrcr_date_start,
            acrcr_date_prev=acrcr_date_prev,
            acrcr_date_next=acrcr_date_next,
            acrcr_date_expire=acrcr_date_expire,
            acrcr_months=acrcr_months,
        )

        return psapiamamortizedexpenses
