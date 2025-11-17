from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ACTXNEXITM")


@_attrs_define
class ACTXNEXITM:
    id: int | Unset = UNSET
    parent_itm_id: int | Unset = UNSET
    txn_itm_id: int | Unset = UNSET
    amt_foreign: float | None | Unset = UNSET
    date_create: datetime.datetime | None | Unset = UNSET
    date_update: datetime.datetime | None | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        parent_itm_id = self.parent_itm_id

        txn_itm_id = self.txn_itm_id

        amt_foreign: float | None | Unset
        if isinstance(self.amt_foreign, Unset):
            amt_foreign = UNSET
        else:
            amt_foreign = self.amt_foreign

        date_create: None | str | Unset
        if isinstance(self.date_create, Unset):
            date_create = UNSET
        elif isinstance(self.date_create, datetime.datetime):
            date_create = self.date_create.isoformat()
        else:
            date_create = self.date_create

        date_update: None | str | Unset
        if isinstance(self.date_update, Unset):
            date_update = UNSET
        elif isinstance(self.date_update, datetime.datetime):
            date_update = self.date_update.isoformat()
        else:
            date_update = self.date_update

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if parent_itm_id is not UNSET:
            field_dict["ParentItmId"] = parent_itm_id
        if txn_itm_id is not UNSET:
            field_dict["TxnItmId"] = txn_itm_id
        if amt_foreign is not UNSET:
            field_dict["AmtForeign"] = amt_foreign
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        parent_itm_id = d.pop("ParentItmId", UNSET)

        txn_itm_id = d.pop("TxnItmId", UNSET)

        def _parse_amt_foreign(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_foreign = _parse_amt_foreign(d.pop("AmtForeign", UNSET))

        def _parse_date_create(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_create_type_0 = isoparse(data)

                return date_create_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_create = _parse_date_create(d.pop("DateCreate", UNSET))

        def _parse_date_update(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_update_type_0 = isoparse(data)

                return date_update_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_update = _parse_date_update(d.pop("DateUpdate", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        actxnexitm = cls(
            id=id,
            parent_itm_id=parent_itm_id,
            txn_itm_id=txn_itm_id,
            amt_foreign=amt_foreign,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return actxnexitm
