from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceOperationWithItem")


@_attrs_define
class ServiceOperationWithItem:
    job_id: None | str | Unset = UNSET
    job_des: None | str | Unset = UNSET
    itm_typ: int | Unset = UNSET
    sv_itm: None | str | Unset = UNSET
    itm_des: None | str | Unset = UNSET
    amt_reqd: float | Unset = UNSET
    amt_price: float | Unset = UNSET
    inactive: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        job_id: None | str | Unset
        if isinstance(self.job_id, Unset):
            job_id = UNSET
        else:
            job_id = self.job_id

        job_des: None | str | Unset
        if isinstance(self.job_des, Unset):
            job_des = UNSET
        else:
            job_des = self.job_des

        itm_typ = self.itm_typ

        sv_itm: None | str | Unset
        if isinstance(self.sv_itm, Unset):
            sv_itm = UNSET
        else:
            sv_itm = self.sv_itm

        itm_des: None | str | Unset
        if isinstance(self.itm_des, Unset):
            itm_des = UNSET
        else:
            itm_des = self.itm_des

        amt_reqd = self.amt_reqd

        amt_price = self.amt_price

        inactive = self.inactive

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if job_id is not UNSET:
            field_dict["JobId"] = job_id
        if job_des is not UNSET:
            field_dict["JobDes"] = job_des
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if sv_itm is not UNSET:
            field_dict["SvItm"] = sv_itm
        if itm_des is not UNSET:
            field_dict["ItmDes"] = itm_des
        if amt_reqd is not UNSET:
            field_dict["AmtReqd"] = amt_reqd
        if amt_price is not UNSET:
            field_dict["AmtPrice"] = amt_price
        if inactive is not UNSET:
            field_dict["Inactive"] = inactive

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_job_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        job_id = _parse_job_id(d.pop("JobId", UNSET))

        def _parse_job_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        job_des = _parse_job_des(d.pop("JobDes", UNSET))

        itm_typ = d.pop("ItmTyp", UNSET)

        def _parse_sv_itm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sv_itm = _parse_sv_itm(d.pop("SvItm", UNSET))

        def _parse_itm_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        itm_des = _parse_itm_des(d.pop("ItmDes", UNSET))

        amt_reqd = d.pop("AmtReqd", UNSET)

        amt_price = d.pop("AmtPrice", UNSET)

        inactive = d.pop("Inactive", UNSET)

        service_operation_with_item = cls(
            job_id=job_id,
            job_des=job_des,
            itm_typ=itm_typ,
            sv_itm=sv_itm,
            itm_des=itm_des,
            amt_reqd=amt_reqd,
            amt_price=amt_price,
            inactive=inactive,
        )

        return service_operation_with_item
