from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PartDispenseAuthorizationResponse")


@_attrs_define
class PartDispenseAuthorizationResponse:
    response_status_id: int | Unset = UNSET
    response_status_detail: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    partner_emp_id: None | str | Unset = UNSET
    sls_id: None | str | Unset = UNSET
    ops_id: int | Unset = UNSET
    itm_id: int | Unset = UNSET
    prt_id: None | str | Unset = UNSET
    qty: float | Unset = UNSET
    verification_strength: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        response_status_id = self.response_status_id

        response_status_detail: None | str | Unset
        if isinstance(self.response_status_detail, Unset):
            response_status_detail = UNSET
        else:
            response_status_detail = self.response_status_detail

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        partner_emp_id: None | str | Unset
        if isinstance(self.partner_emp_id, Unset):
            partner_emp_id = UNSET
        else:
            partner_emp_id = self.partner_emp_id

        sls_id: None | str | Unset
        if isinstance(self.sls_id, Unset):
            sls_id = UNSET
        else:
            sls_id = self.sls_id

        ops_id = self.ops_id

        itm_id = self.itm_id

        prt_id: None | str | Unset
        if isinstance(self.prt_id, Unset):
            prt_id = UNSET
        else:
            prt_id = self.prt_id

        qty = self.qty

        verification_strength = self.verification_strength

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if response_status_id is not UNSET:
            field_dict["ResponseStatusID"] = response_status_id
        if response_status_detail is not UNSET:
            field_dict["ResponseStatusDetail"] = response_status_detail
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if partner_emp_id is not UNSET:
            field_dict["PartnerEmpId"] = partner_emp_id
        if sls_id is not UNSET:
            field_dict["SlsId"] = sls_id
        if ops_id is not UNSET:
            field_dict["OpsId"] = ops_id
        if itm_id is not UNSET:
            field_dict["ItmId"] = itm_id
        if prt_id is not UNSET:
            field_dict["PrtId"] = prt_id
        if qty is not UNSET:
            field_dict["Qty"] = qty
        if verification_strength is not UNSET:
            field_dict["VerificationStrength"] = verification_strength

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        response_status_id = d.pop("ResponseStatusID", UNSET)

        def _parse_response_status_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        response_status_detail = _parse_response_status_detail(d.pop("ResponseStatusDetail", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_partner_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner_emp_id = _parse_partner_emp_id(d.pop("PartnerEmpId", UNSET))

        def _parse_sls_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_id = _parse_sls_id(d.pop("SlsId", UNSET))

        ops_id = d.pop("OpsId", UNSET)

        itm_id = d.pop("ItmId", UNSET)

        def _parse_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_id = _parse_prt_id(d.pop("PrtId", UNSET))

        qty = d.pop("Qty", UNSET)

        verification_strength = d.pop("VerificationStrength", UNSET)

        part_dispense_authorization_response = cls(
            response_status_id=response_status_id,
            response_status_detail=response_status_detail,
            emp_id=emp_id,
            partner_emp_id=partner_emp_id,
            sls_id=sls_id,
            ops_id=ops_id,
            itm_id=itm_id,
            prt_id=prt_id,
            qty=qty,
            verification_strength=verification_strength,
        )

        return part_dispense_authorization_response
