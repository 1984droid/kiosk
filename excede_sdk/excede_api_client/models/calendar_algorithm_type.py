from enum import Enum


class CalendarAlgorithmType(str, Enum):
    LUNARCALENDAR = "LunarCalendar"
    LUNISOLARCALENDAR = "LunisolarCalendar"
    SOLARCALENDAR = "SolarCalendar"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
