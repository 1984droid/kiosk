# app/services/dashboard_service.py
from __future__ import annotations

from typing import Any

from app.infrastructure.excede_client import ExcedeGateway
from app.schemas.dashboard import DashboardSummary, StatusCounts


class DashboardService:
    def __init__(self, excede: ExcedeGateway) -> None:
        self._excede = excede

    def get_service_dashboard(
        self,
        branch_id: str | None = None,
    ) -> DashboardSummary:
        # Build WHERE clause using OData syntax (not SQL!)
        # Posted eq 0 means not posted (open)
        where_parts = ["Posted eq 0"]
        if branch_id:
            where_parts.append(f'BrnId eq "{branch_id}"')
        where_clause = " and ".join(where_parts)

        rows = self._excede.search_service_order_headers(
            where=where_clause,
            order_by=None,
            limit=500,
        )

        # Convert SVSLS objects to dicts for easier processing
        row_dicts = [r.to_dict() if hasattr(r, 'to_dict') else r for r in rows]

        total_open = len(row_dicts)

        # Status field in Excede is numeric, but we can count by other criteria
        # For now, provide basic counts - refine these based on your Excede data
        waiting_for_parts = 0  # TODO: Add actual logic based on Excede status codes
        in_progress = 0        # TODO: Add actual logic based on Excede status codes
        ready_for_delivery = 0 # TODO: Add actual logic based on Excede status codes

        return DashboardSummary(
            branch_id=branch_id,
            status_counts=StatusCounts(
                total_open=total_open,
                waiting_for_parts=waiting_for_parts,
                in_progress=in_progress,
                ready_for_delivery=ready_for_delivery,
            ),
        )
