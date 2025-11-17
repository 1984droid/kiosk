from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="COTAXAUTH")


@_attrs_define
class COTAXAUTH:
    id: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    des_2: None | str | Unset = UNSET
    use_zip: int | Unset = UNSET
    tax_des: int | Unset = UNSET
    amt_max: float | Unset = UNSET
    pct: float | Unset = UNSET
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

        des_2: None | str | Unset
        if isinstance(self.des_2, Unset):
            des_2 = UNSET
        else:
            des_2 = self.des_2

        use_zip = self.use_zip

        tax_des = self.tax_des

        amt_max = self.amt_max

        pct = self.pct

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
        if des_2 is not UNSET:
            field_dict["Des2"] = des_2
        if use_zip is not UNSET:
            field_dict["UseZip"] = use_zip
        if tax_des is not UNSET:
            field_dict["TaxDes"] = tax_des
        if amt_max is not UNSET:
            field_dict["AmtMax"] = amt_max
        if pct is not UNSET:
            field_dict["Pct"] = pct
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

        def _parse_des_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des_2 = _parse_des_2(d.pop("Des2", UNSET))

        use_zip = d.pop("UseZip", UNSET)

        tax_des = d.pop("TaxDes", UNSET)

        amt_max = d.pop("AmtMax", UNSET)

        pct = d.pop("Pct", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        cotaxauth = cls(
            id=id,
            des=des,
            des_2=des_2,
            use_zip=use_zip,
            tax_des=tax_des,
            amt_max=amt_max,
            pct=pct,
            ts=ts,
        )

        return cotaxauth
