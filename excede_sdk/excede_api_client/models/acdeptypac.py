from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ACDEPTYPAC")


@_attrs_define
class ACDEPTYPAC:
    id: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    dep_typ_id: None | str | Unset = UNSET
    mca_id_debit: None | str | Unset = UNSET
    mca_id_credit: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        dep_typ_id: None | str | Unset
        if isinstance(self.dep_typ_id, Unset):
            dep_typ_id = UNSET
        else:
            dep_typ_id = self.dep_typ_id

        mca_id_debit: None | str | Unset
        if isinstance(self.mca_id_debit, Unset):
            mca_id_debit = UNSET
        else:
            mca_id_debit = self.mca_id_debit

        mca_id_credit: None | str | Unset
        if isinstance(self.mca_id_credit, Unset):
            mca_id_credit = UNSET
        else:
            mca_id_credit = self.mca_id_credit

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if dep_typ_id is not UNSET:
            field_dict["DepTypId"] = dep_typ_id
        if mca_id_debit is not UNSET:
            field_dict["McaIdDebit"] = mca_id_debit
        if mca_id_credit is not UNSET:
            field_dict["McaIdCredit"] = mca_id_credit
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_dep_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dep_typ_id = _parse_dep_typ_id(d.pop("DepTypId", UNSET))

        def _parse_mca_id_debit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_debit = _parse_mca_id_debit(d.pop("McaIdDebit", UNSET))

        def _parse_mca_id_credit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_credit = _parse_mca_id_credit(d.pop("McaIdCredit", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        acdeptypac = cls(
            id=id,
            brn_id=brn_id,
            dep_typ_id=dep_typ_id,
            mca_id_debit=mca_id_debit,
            mca_id_credit=mca_id_credit,
            ts=ts,
        )

        return acdeptypac
