from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ResourceTokenResponse")


@_attrs_define
class ResourceTokenResponse:
    token_type: None | str | Unset = UNSET
    subject_type: None | str | Unset = UNSET
    subject: None | str | Unset = UNSET
    subject_name: None | str | Unset = UNSET
    alternate_subject: None | str | Unset = UNSET
    alternate_subject_name: None | str | Unset = UNSET
    token: None | str | Unset = UNSET
    token_expires: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        token_type: None | str | Unset
        if isinstance(self.token_type, Unset):
            token_type = UNSET
        else:
            token_type = self.token_type

        subject_type: None | str | Unset
        if isinstance(self.subject_type, Unset):
            subject_type = UNSET
        else:
            subject_type = self.subject_type

        subject: None | str | Unset
        if isinstance(self.subject, Unset):
            subject = UNSET
        else:
            subject = self.subject

        subject_name: None | str | Unset
        if isinstance(self.subject_name, Unset):
            subject_name = UNSET
        else:
            subject_name = self.subject_name

        alternate_subject: None | str | Unset
        if isinstance(self.alternate_subject, Unset):
            alternate_subject = UNSET
        else:
            alternate_subject = self.alternate_subject

        alternate_subject_name: None | str | Unset
        if isinstance(self.alternate_subject_name, Unset):
            alternate_subject_name = UNSET
        else:
            alternate_subject_name = self.alternate_subject_name

        token: None | str | Unset
        if isinstance(self.token, Unset):
            token = UNSET
        else:
            token = self.token

        token_expires: str | Unset = UNSET
        if not isinstance(self.token_expires, Unset):
            token_expires = self.token_expires.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if token_type is not UNSET:
            field_dict["token_type"] = token_type
        if subject_type is not UNSET:
            field_dict["subject_type"] = subject_type
        if subject is not UNSET:
            field_dict["subject"] = subject
        if subject_name is not UNSET:
            field_dict["subject_name"] = subject_name
        if alternate_subject is not UNSET:
            field_dict["alternate_subject"] = alternate_subject
        if alternate_subject_name is not UNSET:
            field_dict["alternate_subject_name"] = alternate_subject_name
        if token is not UNSET:
            field_dict["token"] = token
        if token_expires is not UNSET:
            field_dict["token_expires"] = token_expires

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_token_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_type = _parse_token_type(d.pop("token_type", UNSET))

        def _parse_subject_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subject_type = _parse_subject_type(d.pop("subject_type", UNSET))

        def _parse_subject(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subject = _parse_subject(d.pop("subject", UNSET))

        def _parse_subject_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subject_name = _parse_subject_name(d.pop("subject_name", UNSET))

        def _parse_alternate_subject(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alternate_subject = _parse_alternate_subject(d.pop("alternate_subject", UNSET))

        def _parse_alternate_subject_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alternate_subject_name = _parse_alternate_subject_name(d.pop("alternate_subject_name", UNSET))

        def _parse_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token = _parse_token(d.pop("token", UNSET))

        _token_expires = d.pop("token_expires", UNSET)
        token_expires: datetime.datetime | Unset
        if isinstance(_token_expires, Unset):
            token_expires = UNSET
        else:
            token_expires = isoparse(_token_expires)

        resource_token_response = cls(
            token_type=token_type,
            subject_type=subject_type,
            subject=subject,
            subject_name=subject_name,
            alternate_subject=alternate_subject,
            alternate_subject_name=alternate_subject_name,
            token=token,
            token_expires=token_expires,
        )

        return resource_token_response
