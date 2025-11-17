from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="COSHFEMP")


@_attrs_define
class COSHFEMP:
    shf_id: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    emp_name: None | str | Unset = UNSET
    hrs_typ: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        shf_id: None | str | Unset
        if isinstance(self.shf_id, Unset):
            shf_id = UNSET
        else:
            shf_id = self.shf_id

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        emp_name: None | str | Unset
        if isinstance(self.emp_name, Unset):
            emp_name = UNSET
        else:
            emp_name = self.emp_name

        hrs_typ = self.hrs_typ

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if shf_id is not UNSET:
            field_dict["ShfId"] = shf_id
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if emp_name is not UNSET:
            field_dict["EmpName"] = emp_name
        if hrs_typ is not UNSET:
            field_dict["HrsTyp"] = hrs_typ
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_shf_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shf_id = _parse_shf_id(d.pop("ShfId", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_emp_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_name = _parse_emp_name(d.pop("EmpName", UNSET))

        hrs_typ = d.pop("HrsTyp", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        coshfemp = cls(
            shf_id=shf_id,
            emp_id=emp_id,
            emp_name=emp_name,
            hrs_typ=hrs_typ,
            ts=ts,
        )

        return coshfemp
