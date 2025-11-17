from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.acmca import ACMCA
    from ..models.acrcritm import ACRCRITM
    from ..models.amortized_expense_item import AmortizedExpenseItem
    from ..models.cotrm import COTRM


T = TypeVar("T", bound="NewAmortizedExpenseRequest")


@_attrs_define
class NewAmortizedExpenseRequest:
    id: None | str | Unset = UNSET
    ref: None | str | Unset = UNSET
    mthd_pct: int | Unset = UNSET
    mca_id: None | str | Unset = UNSET
    trm_id: None | str | Unset = UNSET
    date_prev: datetime.datetime | Unset = UNSET
    date_next: datetime.datetime | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    date_expire: datetime.datetime | Unset = UNSET
    amt_db: float | Unset = UNSET
    amt_cr: float | Unset = UNSET
    ts: None | str | Unset = UNSET
    acrcritm_rcr: list[ACRCRITM] | None | Unset = UNSET
    mca: ACMCA | Unset = UNSET
    trm: COTRM | Unset = UNSET
    items: list[AmortizedExpenseItem] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        ref: None | str | Unset
        if isinstance(self.ref, Unset):
            ref = UNSET
        else:
            ref = self.ref

        mthd_pct = self.mthd_pct

        mca_id: None | str | Unset
        if isinstance(self.mca_id, Unset):
            mca_id = UNSET
        else:
            mca_id = self.mca_id

        trm_id: None | str | Unset
        if isinstance(self.trm_id, Unset):
            trm_id = UNSET
        else:
            trm_id = self.trm_id

        date_prev: str | Unset = UNSET
        if not isinstance(self.date_prev, Unset):
            date_prev = self.date_prev.isoformat()

        date_next: str | Unset = UNSET
        if not isinstance(self.date_next, Unset):
            date_next = self.date_next.isoformat()

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        date_expire: str | Unset = UNSET
        if not isinstance(self.date_expire, Unset):
            date_expire = self.date_expire.isoformat()

        amt_db = self.amt_db

        amt_cr = self.amt_cr

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        acrcritm_rcr: list[dict[str, Any]] | None | Unset
        if isinstance(self.acrcritm_rcr, Unset):
            acrcritm_rcr = UNSET
        elif isinstance(self.acrcritm_rcr, list):
            acrcritm_rcr = []
            for acrcritm_rcr_type_0_item_data in self.acrcritm_rcr:
                acrcritm_rcr_type_0_item = acrcritm_rcr_type_0_item_data.to_dict()
                acrcritm_rcr.append(acrcritm_rcr_type_0_item)

        else:
            acrcritm_rcr = self.acrcritm_rcr

        mca: dict[str, Any] | Unset = UNSET
        if not isinstance(self.mca, Unset):
            mca = self.mca.to_dict()

        trm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.trm, Unset):
            trm = self.trm.to_dict()

        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)

        else:
            items = self.items

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if ref is not UNSET:
            field_dict["Ref"] = ref
        if mthd_pct is not UNSET:
            field_dict["MthdPct"] = mthd_pct
        if mca_id is not UNSET:
            field_dict["McaId"] = mca_id
        if trm_id is not UNSET:
            field_dict["TrmId"] = trm_id
        if date_prev is not UNSET:
            field_dict["DatePrev"] = date_prev
        if date_next is not UNSET:
            field_dict["DateNext"] = date_next
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if date_expire is not UNSET:
            field_dict["DateExpire"] = date_expire
        if amt_db is not UNSET:
            field_dict["AmtDb"] = amt_db
        if amt_cr is not UNSET:
            field_dict["AmtCr"] = amt_cr
        if ts is not UNSET:
            field_dict["TS"] = ts
        if acrcritm_rcr is not UNSET:
            field_dict["ACRCRITM_Rcr"] = acrcritm_rcr
        if mca is not UNSET:
            field_dict["Mca"] = mca
        if trm is not UNSET:
            field_dict["Trm"] = trm
        if items is not UNSET:
            field_dict["Items"] = items

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.acmca import ACMCA
        from ..models.acrcritm import ACRCRITM
        from ..models.amortized_expense_item import AmortizedExpenseItem
        from ..models.cotrm import COTRM

        d = dict(src_dict)

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("Id", UNSET))

        def _parse_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ref = _parse_ref(d.pop("Ref", UNSET))

        mthd_pct = d.pop("MthdPct", UNSET)

        def _parse_mca_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id = _parse_mca_id(d.pop("McaId", UNSET))

        def _parse_trm_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trm_id = _parse_trm_id(d.pop("TrmId", UNSET))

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

        amt_db = d.pop("AmtDb", UNSET)

        amt_cr = d.pop("AmtCr", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        def _parse_acrcritm_rcr(data: object) -> list[ACRCRITM] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                acrcritm_rcr_type_0 = []
                _acrcritm_rcr_type_0 = data
                for acrcritm_rcr_type_0_item_data in _acrcritm_rcr_type_0:
                    acrcritm_rcr_type_0_item = ACRCRITM.from_dict(acrcritm_rcr_type_0_item_data)

                    acrcritm_rcr_type_0.append(acrcritm_rcr_type_0_item)

                return acrcritm_rcr_type_0
            except:  # noqa: E722
                pass
            return cast(list[ACRCRITM] | None | Unset, data)

        acrcritm_rcr = _parse_acrcritm_rcr(d.pop("ACRCRITM_Rcr", UNSET))

        _mca = d.pop("Mca", UNSET)
        mca: ACMCA | Unset
        if isinstance(_mca, Unset):
            mca = UNSET
        else:
            mca = ACMCA.from_dict(_mca)

        _trm = d.pop("Trm", UNSET)
        trm: COTRM | Unset
        if isinstance(_trm, Unset):
            trm = UNSET
        else:
            trm = COTRM.from_dict(_trm)

        def _parse_items(data: object) -> list[AmortizedExpenseItem] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in _items_type_0:
                    items_type_0_item = AmortizedExpenseItem.from_dict(items_type_0_item_data)

                    items_type_0.append(items_type_0_item)

                return items_type_0
            except:  # noqa: E722
                pass
            return cast(list[AmortizedExpenseItem] | None | Unset, data)

        items = _parse_items(d.pop("Items", UNSET))

        new_amortized_expense_request = cls(
            id=id,
            ref=ref,
            mthd_pct=mthd_pct,
            mca_id=mca_id,
            trm_id=trm_id,
            date_prev=date_prev,
            date_next=date_next,
            date_create=date_create,
            date_update=date_update,
            date_expire=date_expire,
            amt_db=amt_db,
            amt_cr=amt_cr,
            ts=ts,
            acrcritm_rcr=acrcritm_rcr,
            mca=mca,
            trm=trm,
            items=items,
        )

        return new_amortized_expense_request
