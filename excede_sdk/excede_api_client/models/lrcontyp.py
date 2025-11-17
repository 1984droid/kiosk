from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="LRCONTYP")


@_attrs_define
class LRCONTYP:
    id: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    con_typ: int | Unset = UNSET
    bill_in_arrears: int | Unset = UNSET
    max_prd: int | Unset = UNSET
    requirements: int | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        con_typ = self.con_typ

        bill_in_arrears = self.bill_in_arrears

        max_prd = self.max_prd

        requirements = self.requirements

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if des is not UNSET:
            field_dict["Des"] = des
        if con_typ is not UNSET:
            field_dict["ConTyp"] = con_typ
        if bill_in_arrears is not UNSET:
            field_dict["BillInArrears"] = bill_in_arrears
        if max_prd is not UNSET:
            field_dict["MaxPrd"] = max_prd
        if requirements is not UNSET:
            field_dict["Requirements"] = requirements
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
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

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        con_typ = d.pop("ConTyp", UNSET)

        bill_in_arrears = d.pop("BillInArrears", UNSET)

        max_prd = d.pop("MaxPrd", UNSET)

        requirements = d.pop("Requirements", UNSET)

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        lrcontyp = cls(
            id=id,
            des=des,
            con_typ=con_typ,
            bill_in_arrears=bill_in_arrears,
            max_prd=max_prd,
            requirements=requirements,
            cus_id=cus_id,
            ts=ts,
        )

        return lrcontyp
