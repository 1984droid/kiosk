from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="VHSLSINS")


@_attrs_define
class VHSLSINS:
    id: int | Unset = UNSET
    sls_id: None | str | Unset = UNSET
    ins_id: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    typ: int | Unset = UNSET
    ven_id: None | str | Unset = UNSET
    ven_name: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    disabled_days: int | Unset = UNSET
    policy_nbr: None | str | Unset = UNSET
    beneficiary_name: None | str | Unset = UNSET
    beneficiary_relation: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        sls_id: None | str | Unset
        if isinstance(self.sls_id, Unset):
            sls_id = UNSET
        else:
            sls_id = self.sls_id

        ins_id: None | str | Unset
        if isinstance(self.ins_id, Unset):
            ins_id = UNSET
        else:
            ins_id = self.ins_id

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        typ = self.typ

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

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        disabled_days = self.disabled_days

        policy_nbr: None | str | Unset
        if isinstance(self.policy_nbr, Unset):
            policy_nbr = UNSET
        else:
            policy_nbr = self.policy_nbr

        beneficiary_name: None | str | Unset
        if isinstance(self.beneficiary_name, Unset):
            beneficiary_name = UNSET
        else:
            beneficiary_name = self.beneficiary_name

        beneficiary_relation: None | str | Unset
        if isinstance(self.beneficiary_relation, Unset):
            beneficiary_relation = UNSET
        else:
            beneficiary_relation = self.beneficiary_relation

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if sls_id is not UNSET:
            field_dict["SlsId"] = sls_id
        if ins_id is not UNSET:
            field_dict["InsId"] = ins_id
        if des is not UNSET:
            field_dict["Des"] = des
        if typ is not UNSET:
            field_dict["Typ"] = typ
        if ven_id is not UNSET:
            field_dict["VenId"] = ven_id
        if ven_name is not UNSET:
            field_dict["VenName"] = ven_name
        if notes is not UNSET:
            field_dict["Notes"] = notes
        if disabled_days is not UNSET:
            field_dict["DisabledDays"] = disabled_days
        if policy_nbr is not UNSET:
            field_dict["PolicyNbr"] = policy_nbr
        if beneficiary_name is not UNSET:
            field_dict["BeneficiaryName"] = beneficiary_name
        if beneficiary_relation is not UNSET:
            field_dict["BeneficiaryRelation"] = beneficiary_relation
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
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

        def _parse_sls_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_id = _parse_sls_id(d.pop("SlsId", UNSET))

        def _parse_ins_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ins_id = _parse_ins_id(d.pop("InsId", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        typ = d.pop("Typ", UNSET)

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

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("Notes", UNSET))

        disabled_days = d.pop("DisabledDays", UNSET)

        def _parse_policy_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        policy_nbr = _parse_policy_nbr(d.pop("PolicyNbr", UNSET))

        def _parse_beneficiary_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        beneficiary_name = _parse_beneficiary_name(d.pop("BeneficiaryName", UNSET))

        def _parse_beneficiary_relation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        beneficiary_relation = _parse_beneficiary_relation(d.pop("BeneficiaryRelation", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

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

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        vhslsins = cls(
            id=id,
            sls_id=sls_id,
            ins_id=ins_id,
            des=des,
            typ=typ,
            ven_id=ven_id,
            ven_name=ven_name,
            notes=notes,
            disabled_days=disabled_days,
            policy_nbr=policy_nbr,
            beneficiary_name=beneficiary_name,
            beneficiary_relation=beneficiary_relation,
            emp_id=emp_id,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return vhslsins
