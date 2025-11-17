# app/services/calendar_service.py
from __future__ import annotations

from datetime import date
from typing import Any, Iterable

from app.infrastructure.excede_client import ExcedeGateway
from app.schemas.calendar import CalendarEvent


class CalendarService:
    def __init__(self, excede: ExcedeGateway) -> None:
        self._excede = excede

    def get_workorder_events_for_day(
        self,
        target_date: date,
        branch_id: str | None = None,
    ) -> list[CalendarEvent]:
        # You will probably need a different Excede endpoint here;
        # this is just a pattern.
        where_parts = [f"DteSlsOrder = '{target_date.isoformat()}'"]
        if branch_id:
            where_parts.append(f"BrnId = '{branch_id}'")
        where_clause = " AND ".join(where_parts)

        rows: Iterable[dict[str, Any]] = self._excede.search_service_order_headers(
            where=where_clause,
            order_by="DteSlsOrder",
            limit=200,
        )

        events: list[CalendarEvent] = []
        for r in rows:
            # TODO: adjust field names to your generated models / response dicts
            events.append(
                CalendarEvent(
                    workorder_id=str(r.get("Id") or r.get("SlsOrderId")),
                    ro_number=r.get("SlsOrderNo"),
                    tech_id=r.get("TechId"),
                    customer_name=r.get("CustomerName"),
                    start=r.get("SchedStart"),  # must be datetime
                    end=r.get("SchedEnd"),      # must be datetime
                    status=r.get("Status"),
                    bay=r.get("Bay"),
                )
            )
        return events
