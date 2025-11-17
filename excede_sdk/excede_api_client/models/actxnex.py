from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ACTXNEX")


@_attrs_define
class ACTXNEX:
    id: int | Unset = UNSET
    origin: int | None | Unset = UNSET
    txn_id: None | str | Unset = UNSET
    trm_id: None | str | Unset = UNSET
    exchange_rate_pur: float | None | Unset = UNSET
    exchange_rate_sls: float | None | Unset = UNSET
    date_create: datetime.datetime | None | Unset = UNSET
    date_update: datetime.datetime | None | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        origin: int | None | Unset
        if isinstance(self.origin, Unset):
            origin = UNSET
        else:
            origin = self.origin

        txn_id: None | str | Unset
        if isinstance(self.txn_id, Unset):
            txn_id = UNSET
        else:
            txn_id = self.txn_id

        trm_id: None | str | Unset
        if isinstance(self.trm_id, Unset):
            trm_id = UNSET
        else:
            trm_id = self.trm_id

        exchange_rate_pur: float | None | Unset
        if isinstance(self.exchange_rate_pur, Unset):
            exchange_rate_pur = UNSET
        else:
            exchange_rate_pur = self.exchange_rate_pur

        exchange_rate_sls: float | None | Unset
        if isinstance(self.exchange_rate_sls, Unset):
            exchange_rate_sls = UNSET
        else:
            exchange_rate_sls = self.exchange_rate_sls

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
        if origin is not UNSET:
            field_dict["Origin"] = origin
        if txn_id is not UNSET:
            field_dict["TxnId"] = txn_id
        if trm_id is not UNSET:
            field_dict["TrmId"] = trm_id
        if exchange_rate_pur is not UNSET:
            field_dict["ExchangeRatePur"] = exchange_rate_pur
        if exchange_rate_sls is not UNSET:
            field_dict["ExchangeRateSls"] = exchange_rate_sls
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

        def _parse_origin(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        origin = _parse_origin(d.pop("Origin", UNSET))

        def _parse_txn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        txn_id = _parse_txn_id(d.pop("TxnId", UNSET))

        def _parse_trm_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trm_id = _parse_trm_id(d.pop("TrmId", UNSET))

        def _parse_exchange_rate_pur(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        exchange_rate_pur = _parse_exchange_rate_pur(d.pop("ExchangeRatePur", UNSET))

        def _parse_exchange_rate_sls(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        exchange_rate_sls = _parse_exchange_rate_sls(d.pop("ExchangeRateSls", UNSET))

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

        actxnex = cls(
            id=id,
            origin=origin,
            txn_id=txn_id,
            trm_id=trm_id,
            exchange_rate_pur=exchange_rate_pur,
            exchange_rate_sls=exchange_rate_sls,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return actxnex
