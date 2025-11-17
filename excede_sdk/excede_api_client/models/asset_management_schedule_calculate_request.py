from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.vham import VHAM


T = TypeVar("T", bound="AssetManagementScheduleCalculateRequest")


@_attrs_define
class AssetManagementScheduleCalculateRequest:
    entity: VHAM | Unset = UNSET
    exclude_interest_from_balloon: bool | Unset = UNSET
    is_last_day_of_month: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        entity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.entity, Unset):
            entity = self.entity.to_dict()

        exclude_interest_from_balloon = self.exclude_interest_from_balloon

        is_last_day_of_month = self.is_last_day_of_month

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if entity is not UNSET:
            field_dict["Entity"] = entity
        if exclude_interest_from_balloon is not UNSET:
            field_dict["ExcludeInterestFromBalloon"] = exclude_interest_from_balloon
        if is_last_day_of_month is not UNSET:
            field_dict["IsLastDayOfMonth"] = is_last_day_of_month

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.vham import VHAM

        d = dict(src_dict)
        _entity = d.pop("Entity", UNSET)
        entity: VHAM | Unset
        if isinstance(_entity, Unset):
            entity = UNSET
        else:
            entity = VHAM.from_dict(_entity)

        exclude_interest_from_balloon = d.pop("ExcludeInterestFromBalloon", UNSET)

        is_last_day_of_month = d.pop("IsLastDayOfMonth", UNSET)

        asset_management_schedule_calculate_request = cls(
            entity=entity,
            exclude_interest_from_balloon=exclude_interest_from_balloon,
            is_last_day_of_month=is_last_day_of_month,
        )

        return asset_management_schedule_calculate_request
