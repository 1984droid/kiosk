from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="EmbedToken")


@_attrs_define
class EmbedToken:
    token: None | str | Unset = UNSET
    token_id: UUID | Unset = UNSET
    expiration: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        token: None | str | Unset
        if isinstance(self.token, Unset):
            token = UNSET
        else:
            token = self.token

        token_id: str | Unset = UNSET
        if not isinstance(self.token_id, Unset):
            token_id = str(self.token_id)

        expiration: str | Unset = UNSET
        if not isinstance(self.expiration, Unset):
            expiration = self.expiration.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if token is not UNSET:
            field_dict["Token"] = token
        if token_id is not UNSET:
            field_dict["TokenId"] = token_id
        if expiration is not UNSET:
            field_dict["Expiration"] = expiration

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token = _parse_token(d.pop("Token", UNSET))

        _token_id = d.pop("TokenId", UNSET)
        token_id: UUID | Unset
        if isinstance(_token_id, Unset):
            token_id = UNSET
        else:
            token_id = UUID(_token_id)

        _expiration = d.pop("Expiration", UNSET)
        expiration: datetime.datetime | Unset
        if isinstance(_expiration, Unset):
            expiration = UNSET
        else:
            expiration = isoparse(_expiration)

        embed_token = cls(
            token=token,
            token_id=token_id,
            expiration=expiration,
        )

        return embed_token
