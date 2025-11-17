# app/services/service_orders_service.py
from __future__ import annotations

from datetime import date
from typing import Any

from app.infrastructure.excede_client import ExcedeGateway


class ServiceOrdersService:
    def __init__(self, excede: ExcedeGateway) -> None:
        self._excede = excede

    def list_open_orders(
        self,
        branch_id: str | None = None,
        created_from: date | None = None,
        limit: int | None = 200,
    ) -> list[dict[str, Any]]:
        where_parts = ["Status IN ('O', 'IP', 'WP', 'RD')"]
        if branch_id:
            where_parts.append(f"BrnId = '{branch_id}'")
        if created_from:
            where_parts.append(f"DteSlsOrder >= '{created_from.isoformat()}'")
        where_clause = " AND ".join(where_parts)

        rows = self._excede.search_service_order_headers(
            where=where_clause,
            order_by="DteSlsOrder",
            limit=limit,
        )
        # For now just pass through raw dicts; you can wrap in a Pydantic model later.
        return list(rows)
