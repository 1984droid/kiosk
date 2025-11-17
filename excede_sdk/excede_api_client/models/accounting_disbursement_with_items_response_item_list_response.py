from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.accounting_disbursement_with_items_response import AccountingDisbursementWithItemsResponse


T = TypeVar("T", bound="AccountingDisbursementWithItemsResponseItemListResponse")


@_attrs_define
class AccountingDisbursementWithItemsResponseItemListResponse:
    response_message: None | str | Unset = UNSET
    response_exception: None | str | Unset = UNSET
    response_code: int | Unset = UNSET
    item: AccountingDisbursementWithItemsResponse | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        response_message: None | str | Unset
        if isinstance(self.response_message, Unset):
            response_message = UNSET
        else:
            response_message = self.response_message

        response_exception: None | str | Unset
        if isinstance(self.response_exception, Unset):
            response_exception = UNSET
        else:
            response_exception = self.response_exception

        response_code = self.response_code

        item: dict[str, Any] | Unset = UNSET
        if not isinstance(self.item, Unset):
            item = self.item.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if response_message is not UNSET:
            field_dict["ResponseMessage"] = response_message
        if response_exception is not UNSET:
            field_dict["ResponseException"] = response_exception
        if response_code is not UNSET:
            field_dict["ResponseCode"] = response_code
        if item is not UNSET:
            field_dict["Item"] = item

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.accounting_disbursement_with_items_response import AccountingDisbursementWithItemsResponse

        d = dict(src_dict)

        def _parse_response_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        response_message = _parse_response_message(d.pop("ResponseMessage", UNSET))

        def _parse_response_exception(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        response_exception = _parse_response_exception(d.pop("ResponseException", UNSET))

        response_code = d.pop("ResponseCode", UNSET)

        _item = d.pop("Item", UNSET)
        item: AccountingDisbursementWithItemsResponse | Unset
        if isinstance(_item, Unset):
            item = UNSET
        else:
            item = AccountingDisbursementWithItemsResponse.from_dict(_item)

        accounting_disbursement_with_items_response_item_list_response = cls(
            response_message=response_message,
            response_exception=response_exception,
            response_code=response_code,
            item=item,
        )

        return accounting_disbursement_with_items_response_item_list_response
