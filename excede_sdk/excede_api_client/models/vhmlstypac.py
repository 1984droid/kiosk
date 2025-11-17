from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="VHMLSTYPAC")


@_attrs_define
class VHMLSTYPAC:
    id: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    sls_typ_id: None | str | Unset = UNSET
    condition: int | Unset = UNSET
    typ_id: None | str | Unset = UNSET
    itm_typ: int | Unset = UNSET
    vin: None | str | Unset = UNSET
    ac_itm: None | str | Unset = UNSET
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

        sls_typ_id: None | str | Unset
        if isinstance(self.sls_typ_id, Unset):
            sls_typ_id = UNSET
        else:
            sls_typ_id = self.sls_typ_id

        condition = self.condition

        typ_id: None | str | Unset
        if isinstance(self.typ_id, Unset):
            typ_id = UNSET
        else:
            typ_id = self.typ_id

        itm_typ = self.itm_typ

        vin: None | str | Unset
        if isinstance(self.vin, Unset):
            vin = UNSET
        else:
            vin = self.vin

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
        if sls_typ_id is not UNSET:
            field_dict["SlsTypId"] = sls_typ_id
        if condition is not UNSET:
            field_dict["Condition"] = condition
        if typ_id is not UNSET:
            field_dict["TypId"] = typ_id
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if vin is not UNSET:
            field_dict["Vin"] = vin
        if ac_itm is not UNSET:
            field_dict["AcItm"] = ac_itm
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

        def _parse_sls_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_typ_id = _parse_sls_typ_id(d.pop("SlsTypId", UNSET))

        condition = d.pop("Condition", UNSET)

        def _parse_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        typ_id = _parse_typ_id(d.pop("TypId", UNSET))

        itm_typ = d.pop("ItmTyp", UNSET)

        def _parse_vin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vin = _parse_vin(d.pop("Vin", UNSET))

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

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        vhmlstypac = cls(
            id=id,
            brn_id=brn_id,
            sls_typ_id=sls_typ_id,
            condition=condition,
            typ_id=typ_id,
            itm_typ=itm_typ,
            vin=vin,
            ac_itm=ac_itm,
            mca_id_debit=mca_id_debit,
            mca_id_credit=mca_id_credit,
            ts=ts,
        )

        return vhmlstypac
