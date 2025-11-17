from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ACRECTYPAC")


@_attrs_define
class ACRECTYPAC:
    id: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    rec_typ_id: None | str | Unset = UNSET
    sls_typ_id: None | str | Unset = UNSET
    origin: int | Unset = UNSET
    ac_typ: int | Unset = UNSET
    ac_itm: None | str | Unset = UNSET
    mca_id_debit: None | str | Unset = UNSET
    mca_id_credit: None | str | Unset = UNSET
    mca_id_disc: None | str | Unset = UNSET
    mca_id_reserve: None | str | Unset = UNSET
    mca_id_cur_exch_var: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        rec_typ_id: None | str | Unset
        if isinstance(self.rec_typ_id, Unset):
            rec_typ_id = UNSET
        else:
            rec_typ_id = self.rec_typ_id

        sls_typ_id: None | str | Unset
        if isinstance(self.sls_typ_id, Unset):
            sls_typ_id = UNSET
        else:
            sls_typ_id = self.sls_typ_id

        origin = self.origin

        ac_typ = self.ac_typ

        ac_itm: None | str | Unset
        if isinstance(self.ac_itm, Unset):
            ac_itm = UNSET
        else:
            ac_itm = self.ac_itm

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

        mca_id_disc: None | str | Unset
        if isinstance(self.mca_id_disc, Unset):
            mca_id_disc = UNSET
        else:
            mca_id_disc = self.mca_id_disc

        mca_id_reserve: None | str | Unset
        if isinstance(self.mca_id_reserve, Unset):
            mca_id_reserve = UNSET
        else:
            mca_id_reserve = self.mca_id_reserve

        mca_id_cur_exch_var: None | str | Unset
        if isinstance(self.mca_id_cur_exch_var, Unset):
            mca_id_cur_exch_var = UNSET
        else:
            mca_id_cur_exch_var = self.mca_id_cur_exch_var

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
        if rec_typ_id is not UNSET:
            field_dict["RecTypId"] = rec_typ_id
        if sls_typ_id is not UNSET:
            field_dict["SlsTypId"] = sls_typ_id
        if origin is not UNSET:
            field_dict["Origin"] = origin
        if ac_typ is not UNSET:
            field_dict["AcTyp"] = ac_typ
        if ac_itm is not UNSET:
            field_dict["AcItm"] = ac_itm
        if mca_id_debit is not UNSET:
            field_dict["McaIdDebit"] = mca_id_debit
        if mca_id_credit is not UNSET:
            field_dict["McaIdCredit"] = mca_id_credit
        if mca_id_disc is not UNSET:
            field_dict["McaIdDisc"] = mca_id_disc
        if mca_id_reserve is not UNSET:
            field_dict["McaIdReserve"] = mca_id_reserve
        if mca_id_cur_exch_var is not UNSET:
            field_dict["McaIdCurExchVar"] = mca_id_cur_exch_var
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

        def _parse_rec_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rec_typ_id = _parse_rec_typ_id(d.pop("RecTypId", UNSET))

        def _parse_sls_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_typ_id = _parse_sls_typ_id(d.pop("SlsTypId", UNSET))

        origin = d.pop("Origin", UNSET)

        ac_typ = d.pop("AcTyp", UNSET)

        def _parse_ac_itm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ac_itm = _parse_ac_itm(d.pop("AcItm", UNSET))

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

        def _parse_mca_id_disc(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_disc = _parse_mca_id_disc(d.pop("McaIdDisc", UNSET))

        def _parse_mca_id_reserve(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_reserve = _parse_mca_id_reserve(d.pop("McaIdReserve", UNSET))

        def _parse_mca_id_cur_exch_var(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_cur_exch_var = _parse_mca_id_cur_exch_var(d.pop("McaIdCurExchVar", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        acrectypac = cls(
            id=id,
            brn_id=brn_id,
            rec_typ_id=rec_typ_id,
            sls_typ_id=sls_typ_id,
            origin=origin,
            ac_typ=ac_typ,
            ac_itm=ac_itm,
            mca_id_debit=mca_id_debit,
            mca_id_credit=mca_id_credit,
            mca_id_disc=mca_id_disc,
            mca_id_reserve=mca_id_reserve,
            mca_id_cur_exch_var=mca_id_cur_exch_var,
            ts=ts,
        )

        return acrectypac
