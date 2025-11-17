from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="VHCTL")


@_attrs_define
class VHCTL:
    id: None | str | Unset = UNSET
    sls_id_auto: int | Unset = UNSET
    sls_id_prefix: None | str | Unset = UNSET
    sls_id_last: int | Unset = UNSET
    pur_id_auto: int | Unset = UNSET
    pur_id_prefix: None | str | Unset = UNSET
    pur_id_last: int | Unset = UNSET
    mls_id_auto: int | Unset = UNSET
    mls_id_prefix: None | str | Unset = UNSET
    mls_id_last: int | Unset = UNSET
    fet_pct: float | Unset = UNSET
    unit_property_pct: float | Unset = UNSET
    ven_id_dmv: None | str | Unset = UNSET
    mca_id_dmv: None | str | Unset = UNSET
    ven_id_new: None | str | Unset = UNSET
    ven_id_used: None | str | Unset = UNSET
    len_id_fin: None | str | Unset = UNSET
    len_id_lse: None | str | Unset = UNSET
    sls_typ_id_fin: None | str | Unset = UNSET
    sls_typ_id_lse: None | str | Unset = UNSET
    ins_id_guaranteed_auto_protection: None | str | Unset = UNSET
    ins_id_credit_life_insurance: None | str | Unset = UNSET
    ins_id_disability_insurance: None | str | Unset = UNSET
    tax_id: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        sls_id_auto = self.sls_id_auto

        sls_id_prefix: None | str | Unset
        if isinstance(self.sls_id_prefix, Unset):
            sls_id_prefix = UNSET
        else:
            sls_id_prefix = self.sls_id_prefix

        sls_id_last = self.sls_id_last

        pur_id_auto = self.pur_id_auto

        pur_id_prefix: None | str | Unset
        if isinstance(self.pur_id_prefix, Unset):
            pur_id_prefix = UNSET
        else:
            pur_id_prefix = self.pur_id_prefix

        pur_id_last = self.pur_id_last

        mls_id_auto = self.mls_id_auto

        mls_id_prefix: None | str | Unset
        if isinstance(self.mls_id_prefix, Unset):
            mls_id_prefix = UNSET
        else:
            mls_id_prefix = self.mls_id_prefix

        mls_id_last = self.mls_id_last

        fet_pct = self.fet_pct

        unit_property_pct = self.unit_property_pct

        ven_id_dmv: None | str | Unset
        if isinstance(self.ven_id_dmv, Unset):
            ven_id_dmv = UNSET
        else:
            ven_id_dmv = self.ven_id_dmv

        mca_id_dmv: None | str | Unset
        if isinstance(self.mca_id_dmv, Unset):
            mca_id_dmv = UNSET
        else:
            mca_id_dmv = self.mca_id_dmv

        ven_id_new: None | str | Unset
        if isinstance(self.ven_id_new, Unset):
            ven_id_new = UNSET
        else:
            ven_id_new = self.ven_id_new

        ven_id_used: None | str | Unset
        if isinstance(self.ven_id_used, Unset):
            ven_id_used = UNSET
        else:
            ven_id_used = self.ven_id_used

        len_id_fin: None | str | Unset
        if isinstance(self.len_id_fin, Unset):
            len_id_fin = UNSET
        else:
            len_id_fin = self.len_id_fin

        len_id_lse: None | str | Unset
        if isinstance(self.len_id_lse, Unset):
            len_id_lse = UNSET
        else:
            len_id_lse = self.len_id_lse

        sls_typ_id_fin: None | str | Unset
        if isinstance(self.sls_typ_id_fin, Unset):
            sls_typ_id_fin = UNSET
        else:
            sls_typ_id_fin = self.sls_typ_id_fin

        sls_typ_id_lse: None | str | Unset
        if isinstance(self.sls_typ_id_lse, Unset):
            sls_typ_id_lse = UNSET
        else:
            sls_typ_id_lse = self.sls_typ_id_lse

        ins_id_guaranteed_auto_protection: None | str | Unset
        if isinstance(self.ins_id_guaranteed_auto_protection, Unset):
            ins_id_guaranteed_auto_protection = UNSET
        else:
            ins_id_guaranteed_auto_protection = self.ins_id_guaranteed_auto_protection

        ins_id_credit_life_insurance: None | str | Unset
        if isinstance(self.ins_id_credit_life_insurance, Unset):
            ins_id_credit_life_insurance = UNSET
        else:
            ins_id_credit_life_insurance = self.ins_id_credit_life_insurance

        ins_id_disability_insurance: None | str | Unset
        if isinstance(self.ins_id_disability_insurance, Unset):
            ins_id_disability_insurance = UNSET
        else:
            ins_id_disability_insurance = self.ins_id_disability_insurance

        tax_id: None | str | Unset
        if isinstance(self.tax_id, Unset):
            tax_id = UNSET
        else:
            tax_id = self.tax_id

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if sls_id_auto is not UNSET:
            field_dict["SlsIdAuto"] = sls_id_auto
        if sls_id_prefix is not UNSET:
            field_dict["SlsIdPrefix"] = sls_id_prefix
        if sls_id_last is not UNSET:
            field_dict["SlsIdLast"] = sls_id_last
        if pur_id_auto is not UNSET:
            field_dict["PurIdAuto"] = pur_id_auto
        if pur_id_prefix is not UNSET:
            field_dict["PurIdPrefix"] = pur_id_prefix
        if pur_id_last is not UNSET:
            field_dict["PurIdLast"] = pur_id_last
        if mls_id_auto is not UNSET:
            field_dict["MlsIdAuto"] = mls_id_auto
        if mls_id_prefix is not UNSET:
            field_dict["MlsIdPrefix"] = mls_id_prefix
        if mls_id_last is not UNSET:
            field_dict["MlsIdLast"] = mls_id_last
        if fet_pct is not UNSET:
            field_dict["FetPct"] = fet_pct
        if unit_property_pct is not UNSET:
            field_dict["UnitPropertyPct"] = unit_property_pct
        if ven_id_dmv is not UNSET:
            field_dict["VenIdDMV"] = ven_id_dmv
        if mca_id_dmv is not UNSET:
            field_dict["McaIdDMV"] = mca_id_dmv
        if ven_id_new is not UNSET:
            field_dict["VenIdNew"] = ven_id_new
        if ven_id_used is not UNSET:
            field_dict["VenIdUsed"] = ven_id_used
        if len_id_fin is not UNSET:
            field_dict["LenIdFin"] = len_id_fin
        if len_id_lse is not UNSET:
            field_dict["LenIdLse"] = len_id_lse
        if sls_typ_id_fin is not UNSET:
            field_dict["SlsTypIdFin"] = sls_typ_id_fin
        if sls_typ_id_lse is not UNSET:
            field_dict["SlsTypIdLse"] = sls_typ_id_lse
        if ins_id_guaranteed_auto_protection is not UNSET:
            field_dict["InsIdGuaranteedAutoProtection"] = ins_id_guaranteed_auto_protection
        if ins_id_credit_life_insurance is not UNSET:
            field_dict["InsIdCreditLifeInsurance"] = ins_id_credit_life_insurance
        if ins_id_disability_insurance is not UNSET:
            field_dict["InsIdDisabilityInsurance"] = ins_id_disability_insurance
        if tax_id is not UNSET:
            field_dict["TaxId"] = tax_id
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

        sls_id_auto = d.pop("SlsIdAuto", UNSET)

        def _parse_sls_id_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_id_prefix = _parse_sls_id_prefix(d.pop("SlsIdPrefix", UNSET))

        sls_id_last = d.pop("SlsIdLast", UNSET)

        pur_id_auto = d.pop("PurIdAuto", UNSET)

        def _parse_pur_id_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pur_id_prefix = _parse_pur_id_prefix(d.pop("PurIdPrefix", UNSET))

        pur_id_last = d.pop("PurIdLast", UNSET)

        mls_id_auto = d.pop("MlsIdAuto", UNSET)

        def _parse_mls_id_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_id_prefix = _parse_mls_id_prefix(d.pop("MlsIdPrefix", UNSET))

        mls_id_last = d.pop("MlsIdLast", UNSET)

        fet_pct = d.pop("FetPct", UNSET)

        unit_property_pct = d.pop("UnitPropertyPct", UNSET)

        def _parse_ven_id_dmv(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_id_dmv = _parse_ven_id_dmv(d.pop("VenIdDMV", UNSET))

        def _parse_mca_id_dmv(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_dmv = _parse_mca_id_dmv(d.pop("McaIdDMV", UNSET))

        def _parse_ven_id_new(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_id_new = _parse_ven_id_new(d.pop("VenIdNew", UNSET))

        def _parse_ven_id_used(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_id_used = _parse_ven_id_used(d.pop("VenIdUsed", UNSET))

        def _parse_len_id_fin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        len_id_fin = _parse_len_id_fin(d.pop("LenIdFin", UNSET))

        def _parse_len_id_lse(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        len_id_lse = _parse_len_id_lse(d.pop("LenIdLse", UNSET))

        def _parse_sls_typ_id_fin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_typ_id_fin = _parse_sls_typ_id_fin(d.pop("SlsTypIdFin", UNSET))

        def _parse_sls_typ_id_lse(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_typ_id_lse = _parse_sls_typ_id_lse(d.pop("SlsTypIdLse", UNSET))

        def _parse_ins_id_guaranteed_auto_protection(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ins_id_guaranteed_auto_protection = _parse_ins_id_guaranteed_auto_protection(
            d.pop("InsIdGuaranteedAutoProtection", UNSET)
        )

        def _parse_ins_id_credit_life_insurance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ins_id_credit_life_insurance = _parse_ins_id_credit_life_insurance(d.pop("InsIdCreditLifeInsurance", UNSET))

        def _parse_ins_id_disability_insurance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ins_id_disability_insurance = _parse_ins_id_disability_insurance(d.pop("InsIdDisabilityInsurance", UNSET))

        def _parse_tax_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_id = _parse_tax_id(d.pop("TaxId", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        vhctl = cls(
            id=id,
            sls_id_auto=sls_id_auto,
            sls_id_prefix=sls_id_prefix,
            sls_id_last=sls_id_last,
            pur_id_auto=pur_id_auto,
            pur_id_prefix=pur_id_prefix,
            pur_id_last=pur_id_last,
            mls_id_auto=mls_id_auto,
            mls_id_prefix=mls_id_prefix,
            mls_id_last=mls_id_last,
            fet_pct=fet_pct,
            unit_property_pct=unit_property_pct,
            ven_id_dmv=ven_id_dmv,
            mca_id_dmv=mca_id_dmv,
            ven_id_new=ven_id_new,
            ven_id_used=ven_id_used,
            len_id_fin=len_id_fin,
            len_id_lse=len_id_lse,
            sls_typ_id_fin=sls_typ_id_fin,
            sls_typ_id_lse=sls_typ_id_lse,
            ins_id_guaranteed_auto_protection=ins_id_guaranteed_auto_protection,
            ins_id_credit_life_insurance=ins_id_credit_life_insurance,
            ins_id_disability_insurance=ins_id_disability_insurance,
            tax_id=tax_id,
            ts=ts,
        )

        return vhctl
