from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.digit_shapes import DigitShapes
from ..types import UNSET, Unset

T = TypeVar("T", bound="NumberFormatInfo")


@_attrs_define
class NumberFormatInfo:
    currency_decimal_digits: int | Unset = UNSET
    currency_decimal_separator: None | str | Unset = UNSET
    is_read_only: bool | Unset = UNSET
    currency_group_sizes: list[int] | None | Unset = UNSET
    number_group_sizes: list[int] | None | Unset = UNSET
    percent_group_sizes: list[int] | None | Unset = UNSET
    currency_group_separator: None | str | Unset = UNSET
    currency_symbol: None | str | Unset = UNSET
    na_n_symbol: None | str | Unset = UNSET
    currency_negative_pattern: int | Unset = UNSET
    number_negative_pattern: int | Unset = UNSET
    percent_positive_pattern: int | Unset = UNSET
    percent_negative_pattern: int | Unset = UNSET
    negative_infinity_symbol: None | str | Unset = UNSET
    negative_sign: None | str | Unset = UNSET
    number_decimal_digits: int | Unset = UNSET
    number_decimal_separator: None | str | Unset = UNSET
    number_group_separator: None | str | Unset = UNSET
    currency_positive_pattern: int | Unset = UNSET
    positive_infinity_symbol: None | str | Unset = UNSET
    positive_sign: None | str | Unset = UNSET
    percent_decimal_digits: int | Unset = UNSET
    percent_decimal_separator: None | str | Unset = UNSET
    percent_group_separator: None | str | Unset = UNSET
    percent_symbol: None | str | Unset = UNSET
    per_mille_symbol: None | str | Unset = UNSET
    native_digits: list[str] | None | Unset = UNSET
    digit_substitution: DigitShapes | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        currency_decimal_digits = self.currency_decimal_digits

        currency_decimal_separator: None | str | Unset
        if isinstance(self.currency_decimal_separator, Unset):
            currency_decimal_separator = UNSET
        else:
            currency_decimal_separator = self.currency_decimal_separator

        is_read_only = self.is_read_only

        currency_group_sizes: list[int] | None | Unset
        if isinstance(self.currency_group_sizes, Unset):
            currency_group_sizes = UNSET
        elif isinstance(self.currency_group_sizes, list):
            currency_group_sizes = self.currency_group_sizes

        else:
            currency_group_sizes = self.currency_group_sizes

        number_group_sizes: list[int] | None | Unset
        if isinstance(self.number_group_sizes, Unset):
            number_group_sizes = UNSET
        elif isinstance(self.number_group_sizes, list):
            number_group_sizes = self.number_group_sizes

        else:
            number_group_sizes = self.number_group_sizes

        percent_group_sizes: list[int] | None | Unset
        if isinstance(self.percent_group_sizes, Unset):
            percent_group_sizes = UNSET
        elif isinstance(self.percent_group_sizes, list):
            percent_group_sizes = self.percent_group_sizes

        else:
            percent_group_sizes = self.percent_group_sizes

        currency_group_separator: None | str | Unset
        if isinstance(self.currency_group_separator, Unset):
            currency_group_separator = UNSET
        else:
            currency_group_separator = self.currency_group_separator

        currency_symbol: None | str | Unset
        if isinstance(self.currency_symbol, Unset):
            currency_symbol = UNSET
        else:
            currency_symbol = self.currency_symbol

        na_n_symbol: None | str | Unset
        if isinstance(self.na_n_symbol, Unset):
            na_n_symbol = UNSET
        else:
            na_n_symbol = self.na_n_symbol

        currency_negative_pattern = self.currency_negative_pattern

        number_negative_pattern = self.number_negative_pattern

        percent_positive_pattern = self.percent_positive_pattern

        percent_negative_pattern = self.percent_negative_pattern

        negative_infinity_symbol: None | str | Unset
        if isinstance(self.negative_infinity_symbol, Unset):
            negative_infinity_symbol = UNSET
        else:
            negative_infinity_symbol = self.negative_infinity_symbol

        negative_sign: None | str | Unset
        if isinstance(self.negative_sign, Unset):
            negative_sign = UNSET
        else:
            negative_sign = self.negative_sign

        number_decimal_digits = self.number_decimal_digits

        number_decimal_separator: None | str | Unset
        if isinstance(self.number_decimal_separator, Unset):
            number_decimal_separator = UNSET
        else:
            number_decimal_separator = self.number_decimal_separator

        number_group_separator: None | str | Unset
        if isinstance(self.number_group_separator, Unset):
            number_group_separator = UNSET
        else:
            number_group_separator = self.number_group_separator

        currency_positive_pattern = self.currency_positive_pattern

        positive_infinity_symbol: None | str | Unset
        if isinstance(self.positive_infinity_symbol, Unset):
            positive_infinity_symbol = UNSET
        else:
            positive_infinity_symbol = self.positive_infinity_symbol

        positive_sign: None | str | Unset
        if isinstance(self.positive_sign, Unset):
            positive_sign = UNSET
        else:
            positive_sign = self.positive_sign

        percent_decimal_digits = self.percent_decimal_digits

        percent_decimal_separator: None | str | Unset
        if isinstance(self.percent_decimal_separator, Unset):
            percent_decimal_separator = UNSET
        else:
            percent_decimal_separator = self.percent_decimal_separator

        percent_group_separator: None | str | Unset
        if isinstance(self.percent_group_separator, Unset):
            percent_group_separator = UNSET
        else:
            percent_group_separator = self.percent_group_separator

        percent_symbol: None | str | Unset
        if isinstance(self.percent_symbol, Unset):
            percent_symbol = UNSET
        else:
            percent_symbol = self.percent_symbol

        per_mille_symbol: None | str | Unset
        if isinstance(self.per_mille_symbol, Unset):
            per_mille_symbol = UNSET
        else:
            per_mille_symbol = self.per_mille_symbol

        native_digits: list[str] | None | Unset
        if isinstance(self.native_digits, Unset):
            native_digits = UNSET
        elif isinstance(self.native_digits, list):
            native_digits = self.native_digits

        else:
            native_digits = self.native_digits

        digit_substitution: str | Unset = UNSET
        if not isinstance(self.digit_substitution, Unset):
            digit_substitution = self.digit_substitution.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if currency_decimal_digits is not UNSET:
            field_dict["CurrencyDecimalDigits"] = currency_decimal_digits
        if currency_decimal_separator is not UNSET:
            field_dict["CurrencyDecimalSeparator"] = currency_decimal_separator
        if is_read_only is not UNSET:
            field_dict["IsReadOnly"] = is_read_only
        if currency_group_sizes is not UNSET:
            field_dict["CurrencyGroupSizes"] = currency_group_sizes
        if number_group_sizes is not UNSET:
            field_dict["NumberGroupSizes"] = number_group_sizes
        if percent_group_sizes is not UNSET:
            field_dict["PercentGroupSizes"] = percent_group_sizes
        if currency_group_separator is not UNSET:
            field_dict["CurrencyGroupSeparator"] = currency_group_separator
        if currency_symbol is not UNSET:
            field_dict["CurrencySymbol"] = currency_symbol
        if na_n_symbol is not UNSET:
            field_dict["NaNSymbol"] = na_n_symbol
        if currency_negative_pattern is not UNSET:
            field_dict["CurrencyNegativePattern"] = currency_negative_pattern
        if number_negative_pattern is not UNSET:
            field_dict["NumberNegativePattern"] = number_negative_pattern
        if percent_positive_pattern is not UNSET:
            field_dict["PercentPositivePattern"] = percent_positive_pattern
        if percent_negative_pattern is not UNSET:
            field_dict["PercentNegativePattern"] = percent_negative_pattern
        if negative_infinity_symbol is not UNSET:
            field_dict["NegativeInfinitySymbol"] = negative_infinity_symbol
        if negative_sign is not UNSET:
            field_dict["NegativeSign"] = negative_sign
        if number_decimal_digits is not UNSET:
            field_dict["NumberDecimalDigits"] = number_decimal_digits
        if number_decimal_separator is not UNSET:
            field_dict["NumberDecimalSeparator"] = number_decimal_separator
        if number_group_separator is not UNSET:
            field_dict["NumberGroupSeparator"] = number_group_separator
        if currency_positive_pattern is not UNSET:
            field_dict["CurrencyPositivePattern"] = currency_positive_pattern
        if positive_infinity_symbol is not UNSET:
            field_dict["PositiveInfinitySymbol"] = positive_infinity_symbol
        if positive_sign is not UNSET:
            field_dict["PositiveSign"] = positive_sign
        if percent_decimal_digits is not UNSET:
            field_dict["PercentDecimalDigits"] = percent_decimal_digits
        if percent_decimal_separator is not UNSET:
            field_dict["PercentDecimalSeparator"] = percent_decimal_separator
        if percent_group_separator is not UNSET:
            field_dict["PercentGroupSeparator"] = percent_group_separator
        if percent_symbol is not UNSET:
            field_dict["PercentSymbol"] = percent_symbol
        if per_mille_symbol is not UNSET:
            field_dict["PerMilleSymbol"] = per_mille_symbol
        if native_digits is not UNSET:
            field_dict["NativeDigits"] = native_digits
        if digit_substitution is not UNSET:
            field_dict["DigitSubstitution"] = digit_substitution

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        currency_decimal_digits = d.pop("CurrencyDecimalDigits", UNSET)

        def _parse_currency_decimal_separator(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency_decimal_separator = _parse_currency_decimal_separator(d.pop("CurrencyDecimalSeparator", UNSET))

        is_read_only = d.pop("IsReadOnly", UNSET)

        def _parse_currency_group_sizes(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                currency_group_sizes_type_0 = cast(list[int], data)

                return currency_group_sizes_type_0
            except:  # noqa: E722
                pass
            return cast(list[int] | None | Unset, data)

        currency_group_sizes = _parse_currency_group_sizes(d.pop("CurrencyGroupSizes", UNSET))

        def _parse_number_group_sizes(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                number_group_sizes_type_0 = cast(list[int], data)

                return number_group_sizes_type_0
            except:  # noqa: E722
                pass
            return cast(list[int] | None | Unset, data)

        number_group_sizes = _parse_number_group_sizes(d.pop("NumberGroupSizes", UNSET))

        def _parse_percent_group_sizes(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                percent_group_sizes_type_0 = cast(list[int], data)

                return percent_group_sizes_type_0
            except:  # noqa: E722
                pass
            return cast(list[int] | None | Unset, data)

        percent_group_sizes = _parse_percent_group_sizes(d.pop("PercentGroupSizes", UNSET))

        def _parse_currency_group_separator(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency_group_separator = _parse_currency_group_separator(d.pop("CurrencyGroupSeparator", UNSET))

        def _parse_currency_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency_symbol = _parse_currency_symbol(d.pop("CurrencySymbol", UNSET))

        def _parse_na_n_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        na_n_symbol = _parse_na_n_symbol(d.pop("NaNSymbol", UNSET))

        currency_negative_pattern = d.pop("CurrencyNegativePattern", UNSET)

        number_negative_pattern = d.pop("NumberNegativePattern", UNSET)

        percent_positive_pattern = d.pop("PercentPositivePattern", UNSET)

        percent_negative_pattern = d.pop("PercentNegativePattern", UNSET)

        def _parse_negative_infinity_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        negative_infinity_symbol = _parse_negative_infinity_symbol(d.pop("NegativeInfinitySymbol", UNSET))

        def _parse_negative_sign(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        negative_sign = _parse_negative_sign(d.pop("NegativeSign", UNSET))

        number_decimal_digits = d.pop("NumberDecimalDigits", UNSET)

        def _parse_number_decimal_separator(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        number_decimal_separator = _parse_number_decimal_separator(d.pop("NumberDecimalSeparator", UNSET))

        def _parse_number_group_separator(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        number_group_separator = _parse_number_group_separator(d.pop("NumberGroupSeparator", UNSET))

        currency_positive_pattern = d.pop("CurrencyPositivePattern", UNSET)

        def _parse_positive_infinity_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        positive_infinity_symbol = _parse_positive_infinity_symbol(d.pop("PositiveInfinitySymbol", UNSET))

        def _parse_positive_sign(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        positive_sign = _parse_positive_sign(d.pop("PositiveSign", UNSET))

        percent_decimal_digits = d.pop("PercentDecimalDigits", UNSET)

        def _parse_percent_decimal_separator(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        percent_decimal_separator = _parse_percent_decimal_separator(d.pop("PercentDecimalSeparator", UNSET))

        def _parse_percent_group_separator(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        percent_group_separator = _parse_percent_group_separator(d.pop("PercentGroupSeparator", UNSET))

        def _parse_percent_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        percent_symbol = _parse_percent_symbol(d.pop("PercentSymbol", UNSET))

        def _parse_per_mille_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        per_mille_symbol = _parse_per_mille_symbol(d.pop("PerMilleSymbol", UNSET))

        def _parse_native_digits(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                native_digits_type_0 = cast(list[str], data)

                return native_digits_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        native_digits = _parse_native_digits(d.pop("NativeDigits", UNSET))

        _digit_substitution = d.pop("DigitSubstitution", UNSET)
        digit_substitution: DigitShapes | Unset
        if isinstance(_digit_substitution, Unset):
            digit_substitution = UNSET
        else:
            digit_substitution = DigitShapes(_digit_substitution)

        number_format_info = cls(
            currency_decimal_digits=currency_decimal_digits,
            currency_decimal_separator=currency_decimal_separator,
            is_read_only=is_read_only,
            currency_group_sizes=currency_group_sizes,
            number_group_sizes=number_group_sizes,
            percent_group_sizes=percent_group_sizes,
            currency_group_separator=currency_group_separator,
            currency_symbol=currency_symbol,
            na_n_symbol=na_n_symbol,
            currency_negative_pattern=currency_negative_pattern,
            number_negative_pattern=number_negative_pattern,
            percent_positive_pattern=percent_positive_pattern,
            percent_negative_pattern=percent_negative_pattern,
            negative_infinity_symbol=negative_infinity_symbol,
            negative_sign=negative_sign,
            number_decimal_digits=number_decimal_digits,
            number_decimal_separator=number_decimal_separator,
            number_group_separator=number_group_separator,
            currency_positive_pattern=currency_positive_pattern,
            positive_infinity_symbol=positive_infinity_symbol,
            positive_sign=positive_sign,
            percent_decimal_digits=percent_decimal_digits,
            percent_decimal_separator=percent_decimal_separator,
            percent_group_separator=percent_group_separator,
            percent_symbol=percent_symbol,
            per_mille_symbol=per_mille_symbol,
            native_digits=native_digits,
            digit_substitution=digit_substitution,
        )

        return number_format_info
