from enum import Enum


class CalendarWeekRule(str, Enum):
    FIRSTDAY = "FirstDay"
    FIRSTFOURDAYWEEK = "FirstFourDayWeek"
    FIRSTFULLWEEK = "FirstFullWeek"

    def __str__(self) -> str:
        return str(self.value)
