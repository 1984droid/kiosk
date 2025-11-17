from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ResourceTokenRequest")


@_attrs_define
class ResourceTokenRequest:
    client_id: None | str | Unset = UNSET
    """ Unique ID assigned to application """
    branch_id: None | str | Unset = UNSET
    """ Branch where transaction will be processed """
    subject_type: None | str | Unset = UNSET
    """ Type of object being authenticated [default = "employee"] """
    subject: None | str | Unset = UNSET
    """ Unique ID of subject """
    password: None | str | Unset = UNSET
    """ Password of subject """
    alternate_subject: None | str | Unset = UNSET
    """ Used for translation """

    def to_dict(self) -> dict[str, Any]:
        client_id: None | str | Unset
        if isinstance(self.client_id, Unset):
            client_id = UNSET
        else:
            client_id = self.client_id

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        else:
            branch_id = self.branch_id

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

        password: None | str | Unset
        if isinstance(self.password, Unset):
            password = UNSET
        else:
            password = self.password

        alternate_subject: None | str | Unset
        if isinstance(self.alternate_subject, Unset):
            alternate_subject = UNSET
        else:
            alternate_subject = self.alternate_subject

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if client_id is not UNSET:
            field_dict["client_id"] = client_id
        if branch_id is not UNSET:
            field_dict["branch_id"] = branch_id
        if subject_type is not UNSET:
            field_dict["subject_type"] = subject_type
        if subject is not UNSET:
            field_dict["subject"] = subject
        if password is not UNSET:
            field_dict["password"] = password
        if alternate_subject is not UNSET:
            field_dict["alternate_subject"] = alternate_subject

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_client_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_id = _parse_client_id(d.pop("client_id", UNSET))

        def _parse_branch_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_id = _parse_branch_id(d.pop("branch_id", UNSET))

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

        def _parse_password(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        password = _parse_password(d.pop("password", UNSET))

        def _parse_alternate_subject(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alternate_subject = _parse_alternate_subject(d.pop("alternate_subject", UNSET))

        resource_token_request = cls(
            client_id=client_id,
            branch_id=branch_id,
            subject_type=subject_type,
            subject=subject,
            password=password,
            alternate_subject=alternate_subject,
        )

        return resource_token_request
