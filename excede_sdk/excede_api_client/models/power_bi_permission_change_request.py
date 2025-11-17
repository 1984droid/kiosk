from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PowerBiPermissionChangeRequest")


@_attrs_define
class PowerBiPermissionChangeRequest:
    shown: list[str] | None | Unset = UNSET
    hidden: list[str] | None | Unset = UNSET
    base_url: None | str | Unset = UNSET
    product_id: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        shown: list[str] | None | Unset
        if isinstance(self.shown, Unset):
            shown = UNSET
        elif isinstance(self.shown, list):
            shown = self.shown

        else:
            shown = self.shown

        hidden: list[str] | None | Unset
        if isinstance(self.hidden, Unset):
            hidden = UNSET
        elif isinstance(self.hidden, list):
            hidden = self.hidden

        else:
            hidden = self.hidden

        base_url: None | str | Unset
        if isinstance(self.base_url, Unset):
            base_url = UNSET
        else:
            base_url = self.base_url

        product_id = self.product_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if shown is not UNSET:
            field_dict["Shown"] = shown
        if hidden is not UNSET:
            field_dict["Hidden"] = hidden
        if base_url is not UNSET:
            field_dict["BaseUrl"] = base_url
        if product_id is not UNSET:
            field_dict["ProductId"] = product_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_shown(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                shown_type_0 = cast(list[str], data)

                return shown_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        shown = _parse_shown(d.pop("Shown", UNSET))

        def _parse_hidden(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                hidden_type_0 = cast(list[str], data)

                return hidden_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        hidden = _parse_hidden(d.pop("Hidden", UNSET))

        def _parse_base_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        base_url = _parse_base_url(d.pop("BaseUrl", UNSET))

        product_id = d.pop("ProductId", UNSET)

        power_bi_permission_change_request = cls(
            shown=shown,
            hidden=hidden,
            base_url=base_url,
            product_id=product_id,
        )

        return power_bi_permission_change_request
