from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.culture_types import CultureTypes
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.calendar import Calendar
    from ..models.compare_info import CompareInfo
    from ..models.date_time_format_info import DateTimeFormatInfo
    from ..models.number_format_info import NumberFormatInfo
    from ..models.text_info import TextInfo


T = TypeVar("T", bound="CultureInfo")


@_attrs_define
class CultureInfo:
    parent: CultureInfo | Unset = UNSET
    lcid: int | Unset = UNSET
    keyboard_layout_id: int | Unset = UNSET
    name: None | str | Unset = UNSET
    ietf_language_tag: None | str | Unset = UNSET
    display_name: None | str | Unset = UNSET
    native_name: None | str | Unset = UNSET
    english_name: None | str | Unset = UNSET
    two_letter_iso_language_name: None | str | Unset = UNSET
    three_letter_iso_language_name: None | str | Unset = UNSET
    three_letter_windows_language_name: None | str | Unset = UNSET
    compare_info: CompareInfo | Unset = UNSET
    text_info: TextInfo | Unset = UNSET
    is_neutral_culture: bool | Unset = UNSET
    culture_types: CultureTypes | Unset = UNSET
    number_format: NumberFormatInfo | Unset = UNSET
    date_time_format: DateTimeFormatInfo | Unset = UNSET
    calendar: Calendar | Unset = UNSET
    optional_calendars: list[Calendar] | None | Unset = UNSET
    use_user_override: bool | Unset = UNSET
    is_read_only: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        parent: dict[str, Any] | Unset = UNSET
        if not isinstance(self.parent, Unset):
            parent = self.parent.to_dict()

        lcid = self.lcid

        keyboard_layout_id = self.keyboard_layout_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        ietf_language_tag: None | str | Unset
        if isinstance(self.ietf_language_tag, Unset):
            ietf_language_tag = UNSET
        else:
            ietf_language_tag = self.ietf_language_tag

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        native_name: None | str | Unset
        if isinstance(self.native_name, Unset):
            native_name = UNSET
        else:
            native_name = self.native_name

        english_name: None | str | Unset
        if isinstance(self.english_name, Unset):
            english_name = UNSET
        else:
            english_name = self.english_name

        two_letter_iso_language_name: None | str | Unset
        if isinstance(self.two_letter_iso_language_name, Unset):
            two_letter_iso_language_name = UNSET
        else:
            two_letter_iso_language_name = self.two_letter_iso_language_name

        three_letter_iso_language_name: None | str | Unset
        if isinstance(self.three_letter_iso_language_name, Unset):
            three_letter_iso_language_name = UNSET
        else:
            three_letter_iso_language_name = self.three_letter_iso_language_name

        three_letter_windows_language_name: None | str | Unset
        if isinstance(self.three_letter_windows_language_name, Unset):
            three_letter_windows_language_name = UNSET
        else:
            three_letter_windows_language_name = self.three_letter_windows_language_name

        compare_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.compare_info, Unset):
            compare_info = self.compare_info.to_dict()

        text_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.text_info, Unset):
            text_info = self.text_info.to_dict()

        is_neutral_culture = self.is_neutral_culture

        culture_types: str | Unset = UNSET
        if not isinstance(self.culture_types, Unset):
            culture_types = self.culture_types.value

        number_format: dict[str, Any] | Unset = UNSET
        if not isinstance(self.number_format, Unset):
            number_format = self.number_format.to_dict()

        date_time_format: dict[str, Any] | Unset = UNSET
        if not isinstance(self.date_time_format, Unset):
            date_time_format = self.date_time_format.to_dict()

        calendar: dict[str, Any] | Unset = UNSET
        if not isinstance(self.calendar, Unset):
            calendar = self.calendar.to_dict()

        optional_calendars: list[dict[str, Any]] | None | Unset
        if isinstance(self.optional_calendars, Unset):
            optional_calendars = UNSET
        elif isinstance(self.optional_calendars, list):
            optional_calendars = []
            for optional_calendars_type_0_item_data in self.optional_calendars:
                optional_calendars_type_0_item = optional_calendars_type_0_item_data.to_dict()
                optional_calendars.append(optional_calendars_type_0_item)

        else:
            optional_calendars = self.optional_calendars

        use_user_override = self.use_user_override

        is_read_only = self.is_read_only

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if parent is not UNSET:
            field_dict["Parent"] = parent
        if lcid is not UNSET:
            field_dict["LCID"] = lcid
        if keyboard_layout_id is not UNSET:
            field_dict["KeyboardLayoutId"] = keyboard_layout_id
        if name is not UNSET:
            field_dict["Name"] = name
        if ietf_language_tag is not UNSET:
            field_dict["IetfLanguageTag"] = ietf_language_tag
        if display_name is not UNSET:
            field_dict["DisplayName"] = display_name
        if native_name is not UNSET:
            field_dict["NativeName"] = native_name
        if english_name is not UNSET:
            field_dict["EnglishName"] = english_name
        if two_letter_iso_language_name is not UNSET:
            field_dict["TwoLetterISOLanguageName"] = two_letter_iso_language_name
        if three_letter_iso_language_name is not UNSET:
            field_dict["ThreeLetterISOLanguageName"] = three_letter_iso_language_name
        if three_letter_windows_language_name is not UNSET:
            field_dict["ThreeLetterWindowsLanguageName"] = three_letter_windows_language_name
        if compare_info is not UNSET:
            field_dict["CompareInfo"] = compare_info
        if text_info is not UNSET:
            field_dict["TextInfo"] = text_info
        if is_neutral_culture is not UNSET:
            field_dict["IsNeutralCulture"] = is_neutral_culture
        if culture_types is not UNSET:
            field_dict["CultureTypes"] = culture_types
        if number_format is not UNSET:
            field_dict["NumberFormat"] = number_format
        if date_time_format is not UNSET:
            field_dict["DateTimeFormat"] = date_time_format
        if calendar is not UNSET:
            field_dict["Calendar"] = calendar
        if optional_calendars is not UNSET:
            field_dict["OptionalCalendars"] = optional_calendars
        if use_user_override is not UNSET:
            field_dict["UseUserOverride"] = use_user_override
        if is_read_only is not UNSET:
            field_dict["IsReadOnly"] = is_read_only

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.calendar import Calendar
        from ..models.compare_info import CompareInfo
        from ..models.date_time_format_info import DateTimeFormatInfo
        from ..models.number_format_info import NumberFormatInfo
        from ..models.text_info import TextInfo

        d = dict(src_dict)
        _parent = d.pop("Parent", UNSET)
        parent: CultureInfo | Unset
        if isinstance(_parent, Unset):
            parent = UNSET
        else:
            parent = CultureInfo.from_dict(_parent)

        lcid = d.pop("LCID", UNSET)

        keyboard_layout_id = d.pop("KeyboardLayoutId", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        def _parse_ietf_language_tag(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ietf_language_tag = _parse_ietf_language_tag(d.pop("IetfLanguageTag", UNSET))

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("DisplayName", UNSET))

        def _parse_native_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        native_name = _parse_native_name(d.pop("NativeName", UNSET))

        def _parse_english_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        english_name = _parse_english_name(d.pop("EnglishName", UNSET))

        def _parse_two_letter_iso_language_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        two_letter_iso_language_name = _parse_two_letter_iso_language_name(d.pop("TwoLetterISOLanguageName", UNSET))

        def _parse_three_letter_iso_language_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        three_letter_iso_language_name = _parse_three_letter_iso_language_name(
            d.pop("ThreeLetterISOLanguageName", UNSET)
        )

        def _parse_three_letter_windows_language_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        three_letter_windows_language_name = _parse_three_letter_windows_language_name(
            d.pop("ThreeLetterWindowsLanguageName", UNSET)
        )

        _compare_info = d.pop("CompareInfo", UNSET)
        compare_info: CompareInfo | Unset
        if isinstance(_compare_info, Unset):
            compare_info = UNSET
        else:
            compare_info = CompareInfo.from_dict(_compare_info)

        _text_info = d.pop("TextInfo", UNSET)
        text_info: TextInfo | Unset
        if isinstance(_text_info, Unset):
            text_info = UNSET
        else:
            text_info = TextInfo.from_dict(_text_info)

        is_neutral_culture = d.pop("IsNeutralCulture", UNSET)

        _culture_types = d.pop("CultureTypes", UNSET)
        culture_types: CultureTypes | Unset
        if isinstance(_culture_types, Unset):
            culture_types = UNSET
        else:
            culture_types = CultureTypes(_culture_types)

        _number_format = d.pop("NumberFormat", UNSET)
        number_format: NumberFormatInfo | Unset
        if isinstance(_number_format, Unset):
            number_format = UNSET
        else:
            number_format = NumberFormatInfo.from_dict(_number_format)

        _date_time_format = d.pop("DateTimeFormat", UNSET)
        date_time_format: DateTimeFormatInfo | Unset
        if isinstance(_date_time_format, Unset):
            date_time_format = UNSET
        else:
            date_time_format = DateTimeFormatInfo.from_dict(_date_time_format)

        _calendar = d.pop("Calendar", UNSET)
        calendar: Calendar | Unset
        if isinstance(_calendar, Unset):
            calendar = UNSET
        else:
            calendar = Calendar.from_dict(_calendar)

        def _parse_optional_calendars(data: object) -> list[Calendar] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                optional_calendars_type_0 = []
                _optional_calendars_type_0 = data
                for optional_calendars_type_0_item_data in _optional_calendars_type_0:
                    optional_calendars_type_0_item = Calendar.from_dict(optional_calendars_type_0_item_data)

                    optional_calendars_type_0.append(optional_calendars_type_0_item)

                return optional_calendars_type_0
            except:  # noqa: E722
                pass
            return cast(list[Calendar] | None | Unset, data)

        optional_calendars = _parse_optional_calendars(d.pop("OptionalCalendars", UNSET))

        use_user_override = d.pop("UseUserOverride", UNSET)

        is_read_only = d.pop("IsReadOnly", UNSET)

        culture_info = cls(
            parent=parent,
            lcid=lcid,
            keyboard_layout_id=keyboard_layout_id,
            name=name,
            ietf_language_tag=ietf_language_tag,
            display_name=display_name,
            native_name=native_name,
            english_name=english_name,
            two_letter_iso_language_name=two_letter_iso_language_name,
            three_letter_iso_language_name=three_letter_iso_language_name,
            three_letter_windows_language_name=three_letter_windows_language_name,
            compare_info=compare_info,
            text_info=text_info,
            is_neutral_culture=is_neutral_culture,
            culture_types=culture_types,
            number_format=number_format,
            date_time_format=date_time_format,
            calendar=calendar,
            optional_calendars=optional_calendars,
            use_user_override=use_user_override,
            is_read_only=is_read_only,
        )

        return culture_info
