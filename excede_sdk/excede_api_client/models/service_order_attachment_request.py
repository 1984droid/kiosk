from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceOrderAttachmentRequest")


@_attrs_define
class ServiceOrderAttachmentRequest:
    sls_id: None | str | Unset = UNSET
    extensions: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        sls_id: None | str | Unset
        if isinstance(self.sls_id, Unset):
            sls_id = UNSET
        else:
            sls_id = self.sls_id

        extensions: list[str] | None | Unset
        if isinstance(self.extensions, Unset):
            extensions = UNSET
        elif isinstance(self.extensions, list):
            extensions = self.extensions

        else:
            extensions = self.extensions

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if sls_id is not UNSET:
            field_dict["SlsId"] = sls_id
        if extensions is not UNSET:
            field_dict["Extensions"] = extensions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_sls_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_id = _parse_sls_id(d.pop("SlsId", UNSET))

        def _parse_extensions(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                extensions_type_0 = cast(list[str], data)

                return extensions_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        extensions = _parse_extensions(d.pop("Extensions", UNSET))

        service_order_attachment_request = cls(
            sls_id=sls_id,
            extensions=extensions,
        )

        return service_order_attachment_request
