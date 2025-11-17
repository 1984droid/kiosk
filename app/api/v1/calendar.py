# app/api/v1/calendar.py
from datetime import date

from fastapi import APIRouter, Depends, Query

from app.core.security import get_api_key
from app.deps import get_calendar_service
from app.schemas.calendar import CalendarEvent
from app.services.calendar_service import CalendarService

router = APIRouter(dependencies=[Depends(get_api_key)])


@router.get("/workorders", response_model=list[CalendarEvent])
def get_workorder_events(
    day: date = Query(..., description="Calendar day (YYYY-MM-DD)"),
    branch_id: str | None = Query(default=None),
    service: CalendarService = Depends(get_calendar_service),
) -> list[CalendarEvent]:
    return service.get_workorder_events_for_day(
        target_date=day,
        branch_id=branch_id,
    )
