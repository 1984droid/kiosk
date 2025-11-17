from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PartDispenseAuthorizationRequest")


@_attrs_define
class PartDispenseAuthorizationRequest:
    prt_id: str
    qty: float | Unset = UNSET
    verification_strength: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        prt_id = self.prt_id

        qty = self.qty

        verification_strength = self.verification_strength

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "PrtId": prt_id,
            }
        )
        if qty is not UNSET:
            field_dict["Qty"] = qty
        if verification_strength is not UNSET:
            field_dict["VerificationStrength"] = verification_strength

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        prt_id = d.pop("PrtId")

        qty = d.pop("Qty", UNSET)

        verification_strength = d.pop("VerificationStrength", UNSET)

        part_dispense_authorization_request = cls(
            prt_id=prt_id,
            qty=qty,
            verification_strength=verification_strength,
        )

        return part_dispense_authorization_request
