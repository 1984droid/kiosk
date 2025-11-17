from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.calendar_week_rule import CalendarWeekRule
from ..models.day_of_week import DayOfWeek
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.calendar import Calendar


T = TypeVar("T", bound="DateTimeFormatInfo")


@_attrs_define
class DateTimeFormatInfo:
    am_designator: None | str | Unset = UNSET
    calendar: Calendar | Unset = UNSET
    date_separator: None | str | Unset = UNSET
    first_day_of_week: DayOfWeek | Unset = UNSET
    calendar_week_rule: CalendarWeekRule | Unset = UNSET
    full_date_time_pattern: None | str | Unset = UNSET
    long_date_pattern: None | str | Unset = UNSET
    long_time_pattern: None | str | Unset = UNSET
    month_day_pattern: None | str | Unset = UNSET
    pm_designator: None | str | Unset = UNSET
    rfc1123_pattern: None | str | Unset = UNSET
    short_date_pattern: None | str | Unset = UNSET
    short_time_pattern: None | str | Unset = UNSET
    sortable_date_time_pattern: None | str | Unset = UNSET
    time_separator: None | str | Unset = UNSET
    universal_sortable_date_time_pattern: None | str | Unset = UNSET
    year_month_pattern: None | str | Unset = UNSET
    abbreviated_day_names: list[str] | None | Unset = UNSET
    shortest_day_names: list[str] | None | Unset = UNSET
    day_names: list[str] | None | Unset = UNSET
    abbreviated_month_names: list[str] | None | Unset = UNSET
    month_names: list[str] | None | Unset = UNSET
    is_read_only: bool | Unset = UNSET
    native_calendar_name: None | str | Unset = UNSET
    abbreviated_month_genitive_names: list[str] | None | Unset = UNSET
    month_genitive_names: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        am_designator: None | str | Unset
        if isinstance(self.am_designator, Unset):
            am_designator = UNSET
        else:
            am_designator = self.am_designator

        calendar: dict[str, Any] | Unset = UNSET
        if not isinstance(self.calendar, Unset):
            calendar = self.calendar.to_dict()

        date_separator: None | str | Unset
        if isinstance(self.date_separator, Unset):
            date_separator = UNSET
        else:
            date_separator = self.date_separator

        first_day_of_week: str | Unset = UNSET
        if not isinstance(self.first_day_of_week, Unset):
            first_day_of_week = self.first_day_of_week.value

        calendar_week_rule: str | Unset = UNSET
        if not isinstance(self.calendar_week_rule, Unset):
            calendar_week_rule = self.calendar_week_rule.value

        full_date_time_pattern: None | str | Unset
        if isinstance(self.full_date_time_pattern, Unset):
            full_date_time_pattern = UNSET
        else:
            full_date_time_pattern = self.full_date_time_pattern

        long_date_pattern: None | str | Unset
        if isinstance(self.long_date_pattern, Unset):
            long_date_pattern = UNSET
        else:
            long_date_pattern = self.long_date_pattern

        long_time_pattern: None | str | Unset
        if isinstance(self.long_time_pattern, Unset):
            long_time_pattern = UNSET
        else:
            long_time_pattern = self.long_time_pattern

        month_day_pattern: None | str | Unset
        if isinstance(self.month_day_pattern, Unset):
            month_day_pattern = UNSET
        else:
            month_day_pattern = self.month_day_pattern

        pm_designator: None | str | Unset
        if isinstance(self.pm_designator, Unset):
            pm_designator = UNSET
        else:
            pm_designator = self.pm_designator

        rfc1123_pattern: None | str | Unset
        if isinstance(self.rfc1123_pattern, Unset):
            rfc1123_pattern = UNSET
        else:
            rfc1123_pattern = self.rfc1123_pattern

        short_date_pattern: None | str | Unset
        if isinstance(self.short_date_pattern, Unset):
            short_date_pattern = UNSET
        else:
            short_date_pattern = self.short_date_pattern

        short_time_pattern: None | str | Unset
        if isinstance(self.short_time_pattern, Unset):
            short_time_pattern = UNSET
        else:
            short_time_pattern = self.short_time_pattern

        sortable_date_time_pattern: None | str | Unset
        if isinstance(self.sortable_date_time_pattern, Unset):
            sortable_date_time_pattern = UNSET
        else:
            sortable_date_time_pattern = self.sortable_date_time_pattern

        time_separator: None | str | Unset
        if isinstance(self.time_separator, Unset):
            time_separator = UNSET
        else:
            time_separator = self.time_separator

        universal_sortable_date_time_pattern: None | str | Unset
        if isinstance(self.universal_sortable_date_time_pattern, Unset):
            universal_sortable_date_time_pattern = UNSET
        else:
            universal_sortable_date_time_pattern = self.universal_sortable_date_time_pattern

        year_month_pattern: None | str | Unset
        if isinstance(self.year_month_pattern, Unset):
            year_month_pattern = UNSET
        else:
            year_month_pattern = self.year_month_pattern

        abbreviated_day_names: list[str] | None | Unset
        if isinstance(self.abbreviated_day_names, Unset):
            abbreviated_day_names = UNSET
        elif isinstance(self.abbreviated_day_names, list):
            abbreviated_day_names = self.abbreviated_day_names

        else:
            abbreviated_day_names = self.abbreviated_day_names

        shortest_day_names: list[str] | None | Unset
        if isinstance(self.shortest_day_names, Unset):
            shortest_day_names = UNSET
        elif isinstance(self.shortest_day_names, list):
            shortest_day_names = self.shortest_day_names

        else:
            shortest_day_names = self.shortest_day_names

        day_names: list[str] | None | Unset
        if isinstance(self.day_names, Unset):
            day_names = UNSET
        elif isinstance(self.day_names, list):
            day_names = self.day_names

        else:
            day_names = self.day_names

        abbreviated_month_names: list[str] | None | Unset
        if isinstance(self.abbreviated_month_names, Unset):
            abbreviated_month_names = UNSET
        elif isinstance(self.abbreviated_month_names, list):
            abbreviated_month_names = self.abbreviated_month_names

        else:
            abbreviated_month_names = self.abbreviated_month_names

        month_names: list[str] | None | Unset
        if isinstance(self.month_names, Unset):
            month_names = UNSET
        elif isinstance(self.month_names, list):
            month_names = self.month_names

        else:
            month_names = self.month_names

        is_read_only = self.is_read_only

        native_calendar_name: None | str | Unset
        if isinstance(self.native_calendar_name, Unset):
            native_calendar_name = UNSET
        else:
            native_calendar_name = self.native_calendar_name

        abbreviated_month_genitive_names: list[str] | None | Unset
        if isinstance(self.abbreviated_month_genitive_names, Unset):
            abbreviated_month_genitive_names = UNSET
        elif isinstance(self.abbreviated_month_genitive_names, list):
            abbreviated_month_genitive_names = self.abbreviated_month_genitive_names

        else:
            abbreviated_month_genitive_names = self.abbreviated_month_genitive_names

        month_genitive_names: list[str] | None | Unset
        if isinstance(self.month_genitive_names, Unset):
            month_genitive_names = UNSET
        elif isinstance(self.month_genitive_names, list):
            month_genitive_names = self.month_genitive_names

        else:
            month_genitive_names = self.month_genitive_names

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if am_designator is not UNSET:
            field_dict["AMDesignator"] = am_designator
        if calendar is not UNSET:
            field_dict["Calendar"] = calendar
        if date_separator is not UNSET:
            field_dict["DateSeparator"] = date_separator
        if first_day_of_week is not UNSET:
            field_dict["FirstDayOfWeek"] = first_day_of_week
        if calendar_week_rule is not UNSET:
            field_dict["CalendarWeekRule"] = calendar_week_rule
        if full_date_time_pattern is not UNSET:
            field_dict["FullDateTimePattern"] = full_date_time_pattern
        if long_date_pattern is not UNSET:
            field_dict["LongDatePattern"] = long_date_pattern
        if long_time_pattern is not UNSET:
            field_dict["LongTimePattern"] = long_time_pattern
        if month_day_pattern is not UNSET:
            field_dict["MonthDayPattern"] = month_day_pattern
        if pm_designator is not UNSET:
            field_dict["PMDesignator"] = pm_designator
        if rfc1123_pattern is not UNSET:
            field_dict["RFC1123Pattern"] = rfc1123_pattern
        if short_date_pattern is not UNSET:
            field_dict["ShortDatePattern"] = short_date_pattern
        if short_time_pattern is not UNSET:
            field_dict["ShortTimePattern"] = short_time_pattern
        if sortable_date_time_pattern is not UNSET:
            field_dict["SortableDateTimePattern"] = sortable_date_time_pattern
        if time_separator is not UNSET:
            field_dict["TimeSeparator"] = time_separator
        if universal_sortable_date_time_pattern is not UNSET:
            field_dict["UniversalSortableDateTimePattern"] = universal_sortable_date_time_pattern
        if year_month_pattern is not UNSET:
            field_dict["YearMonthPattern"] = year_month_pattern
        if abbreviated_day_names is not UNSET:
            field_dict["AbbreviatedDayNames"] = abbreviated_day_names
        if shortest_day_names is not UNSET:
            field_dict["ShortestDayNames"] = shortest_day_names
        if day_names is not UNSET:
            field_dict["DayNames"] = day_names
        if abbreviated_month_names is not UNSET:
            field_dict["AbbreviatedMonthNames"] = abbreviated_month_names
        if month_names is not UNSET:
            field_dict["MonthNames"] = month_names
        if is_read_only is not UNSET:
            field_dict["IsReadOnly"] = is_read_only
        if native_calendar_name is not UNSET:
            field_dict["NativeCalendarName"] = native_calendar_name
        if abbreviated_month_genitive_names is not UNSET:
            field_dict["AbbreviatedMonthGenitiveNames"] = abbreviated_month_genitive_names
        if month_genitive_names is not UNSET:
            field_dict["MonthGenitiveNames"] = month_genitive_names

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.calendar import Calendar

        d = dict(src_dict)

        def _parse_am_designator(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        am_designator = _parse_am_designator(d.pop("AMDesignator", UNSET))

        _calendar = d.pop("Calendar", UNSET)
        calendar: Calendar | Unset
        if isinstance(_calendar, Unset):
            calendar = UNSET
        else:
            calendar = Calendar.from_dict(_calendar)

        def _parse_date_separator(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        date_separator = _parse_date_separator(d.pop("DateSeparator", UNSET))

        _first_day_of_week = d.pop("FirstDayOfWeek", UNSET)
        first_day_of_week: DayOfWeek | Unset
        if isinstance(_first_day_of_week, Unset):
            first_day_of_week = UNSET
        else:
            first_day_of_week = DayOfWeek(_first_day_of_week)

        _calendar_week_rule = d.pop("CalendarWeekRule", UNSET)
        calendar_week_rule: CalendarWeekRule | Unset
        if isinstance(_calendar_week_rule, Unset):
            calendar_week_rule = UNSET
        else:
            calendar_week_rule = CalendarWeekRule(_calendar_week_rule)

        def _parse_full_date_time_pattern(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        full_date_time_pattern = _parse_full_date_time_pattern(d.pop("FullDateTimePattern", UNSET))

        def _parse_long_date_pattern(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        long_date_pattern = _parse_long_date_pattern(d.pop("LongDatePattern", UNSET))

        def _parse_long_time_pattern(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        long_time_pattern = _parse_long_time_pattern(d.pop("LongTimePattern", UNSET))

        def _parse_month_day_pattern(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        month_day_pattern = _parse_month_day_pattern(d.pop("MonthDayPattern", UNSET))

        def _parse_pm_designator(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pm_designator = _parse_pm_designator(d.pop("PMDesignator", UNSET))

        def _parse_rfc1123_pattern(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rfc1123_pattern = _parse_rfc1123_pattern(d.pop("RFC1123Pattern", UNSET))

        def _parse_short_date_pattern(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        short_date_pattern = _parse_short_date_pattern(d.pop("ShortDatePattern", UNSET))

        def _parse_short_time_pattern(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        short_time_pattern = _parse_short_time_pattern(d.pop("ShortTimePattern", UNSET))

        def _parse_sortable_date_time_pattern(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sortable_date_time_pattern = _parse_sortable_date_time_pattern(d.pop("SortableDateTimePattern", UNSET))

        def _parse_time_separator(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        time_separator = _parse_time_separator(d.pop("TimeSeparator", UNSET))

        def _parse_universal_sortable_date_time_pattern(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        universal_sortable_date_time_pattern = _parse_universal_sortable_date_time_pattern(
            d.pop("UniversalSortableDateTimePattern", UNSET)
        )

        def _parse_year_month_pattern(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        year_month_pattern = _parse_year_month_pattern(d.pop("YearMonthPattern", UNSET))

        def _parse_abbreviated_day_names(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                abbreviated_day_names_type_0 = cast(list[str], data)

                return abbreviated_day_names_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        abbreviated_day_names = _parse_abbreviated_day_names(d.pop("AbbreviatedDayNames", UNSET))

        def _parse_shortest_day_names(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                shortest_day_names_type_0 = cast(list[str], data)

                return shortest_day_names_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        shortest_day_names = _parse_shortest_day_names(d.pop("ShortestDayNames", UNSET))

        def _parse_day_names(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                day_names_type_0 = cast(list[str], data)

                return day_names_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        day_names = _parse_day_names(d.pop("DayNames", UNSET))

        def _parse_abbreviated_month_names(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                abbreviated_month_names_type_0 = cast(list[str], data)

                return abbreviated_month_names_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        abbreviated_month_names = _parse_abbreviated_month_names(d.pop("AbbreviatedMonthNames", UNSET))

        def _parse_month_names(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                month_names_type_0 = cast(list[str], data)

                return month_names_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        month_names = _parse_month_names(d.pop("MonthNames", UNSET))

        is_read_only = d.pop("IsReadOnly", UNSET)

        def _parse_native_calendar_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        native_calendar_name = _parse_native_calendar_name(d.pop("NativeCalendarName", UNSET))

        def _parse_abbreviated_month_genitive_names(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                abbreviated_month_genitive_names_type_0 = cast(list[str], data)

                return abbreviated_month_genitive_names_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        abbreviated_month_genitive_names = _parse_abbreviated_month_genitive_names(
            d.pop("AbbreviatedMonthGenitiveNames", UNSET)
        )

        def _parse_month_genitive_names(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                month_genitive_names_type_0 = cast(list[str], data)

                return month_genitive_names_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        month_genitive_names = _parse_month_genitive_names(d.pop("MonthGenitiveNames", UNSET))

        date_time_format_info = cls(
            am_designator=am_designator,
            calendar=calendar,
            date_separator=date_separator,
            first_day_of_week=first_day_of_week,
            calendar_week_rule=calendar_week_rule,
            full_date_time_pattern=full_date_time_pattern,
            long_date_pattern=long_date_pattern,
            long_time_pattern=long_time_pattern,
            month_day_pattern=month_day_pattern,
            pm_designator=pm_designator,
            rfc1123_pattern=rfc1123_pattern,
            short_date_pattern=short_date_pattern,
            short_time_pattern=short_time_pattern,
            sortable_date_time_pattern=sortable_date_time_pattern,
            time_separator=time_separator,
            universal_sortable_date_time_pattern=universal_sortable_date_time_pattern,
            year_month_pattern=year_month_pattern,
            abbreviated_day_names=abbreviated_day_names,
            shortest_day_names=shortest_day_names,
            day_names=day_names,
            abbreviated_month_names=abbreviated_month_names,
            month_names=month_names,
            is_read_only=is_read_only,
            native_calendar_name=native_calendar_name,
            abbreviated_month_genitive_names=abbreviated_month_genitive_names,
            month_genitive_names=month_genitive_names,
        )

        return date_time_format_info
