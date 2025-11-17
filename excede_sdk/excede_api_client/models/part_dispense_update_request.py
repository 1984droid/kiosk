from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PartDispenseUpdateRequest")


@_attrs_define
class PartDispenseUpdateRequest:
    sls_id: str
    ops_id: int
    itm_id: int
    prt_id: str
    qty: float
    verification_strength: int | Unset = UNSET
    top_off_percent: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        sls_id = self.sls_id

        ops_id = self.ops_id

        itm_id = self.itm_id

        prt_id = self.prt_id

        qty = self.qty

        verification_strength = self.verification_strength

        top_off_percent = self.top_off_percent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "SlsId": sls_id,
                "OpsId": ops_id,
                "ItmId": itm_id,
                "PrtId": prt_id,
                "Qty": qty,
            }
        )
        if verification_strength is not UNSET:
            field_dict["VerificationStrength"] = verification_strength
        if top_off_percent is not UNSET:
            field_dict["TopOffPercent"] = top_off_percent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sls_id = d.pop("SlsId")

        ops_id = d.pop("OpsId")

        itm_id = d.pop("ItmId")

        prt_id = d.pop("PrtId")

        qty = d.pop("Qty")

        verification_strength = d.pop("VerificationStrength", UNSET)

        top_off_percent = d.pop("TopOffPercent", UNSET)

        part_dispense_update_request = cls(
            sls_id=sls_id,
            ops_id=ops_id,
            itm_id=itm_id,
            prt_id=prt_id,
            qty=qty,
            verification_strength=verification_strength,
            top_off_percent=top_off_percent,
        )

        return part_dispense_update_request
