from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.embed_token import EmbedToken


T = TypeVar("T", bound="PowerBIEmbedConfig")


@_attrs_define
class PowerBIEmbedConfig:
    id: UUID | Unset = UNSET
    type_: None | str | Unset = UNSET
    embed_url: None | str | Unset = UNSET
    embed_token: EmbedToken | Unset = UNSET
    minutes_to_expiration: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        embed_url: None | str | Unset
        if isinstance(self.embed_url, Unset):
            embed_url = UNSET
        else:
            embed_url = self.embed_url

        embed_token: dict[str, Any] | Unset = UNSET
        if not isinstance(self.embed_token, Unset):
            embed_token = self.embed_token.to_dict()

        minutes_to_expiration = self.minutes_to_expiration

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if type_ is not UNSET:
            field_dict["Type"] = type_
        if embed_url is not UNSET:
            field_dict["EmbedUrl"] = embed_url
        if embed_token is not UNSET:
            field_dict["EmbedToken"] = embed_token
        if minutes_to_expiration is not UNSET:
            field_dict["MinutesToExpiration"] = minutes_to_expiration

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.embed_token import EmbedToken

        d = dict(src_dict)
        _id = d.pop("Id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("Type", UNSET))

        def _parse_embed_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        embed_url = _parse_embed_url(d.pop("EmbedUrl", UNSET))

        _embed_token = d.pop("EmbedToken", UNSET)
        embed_token: EmbedToken | Unset
        if isinstance(_embed_token, Unset):
            embed_token = UNSET
        else:
            embed_token = EmbedToken.from_dict(_embed_token)

        minutes_to_expiration = d.pop("MinutesToExpiration", UNSET)

        power_bi_embed_config = cls(
            id=id,
            type_=type_,
            embed_url=embed_url,
            embed_token=embed_token,
            minutes_to_expiration=minutes_to_expiration,
        )

        return power_bi_embed_config
