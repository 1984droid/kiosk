# app/schemas/calendar.py
from datetime import datetime
from pydantic import BaseModel


class CalendarEvent(BaseModel):
    workorder_id: str
    ro_number: str | None = None
    tech_id: str | None = None
    customer_name: str | None = None

    start: datetime
    end: datetime

    status: str | None = None
    bay: str | None = None
