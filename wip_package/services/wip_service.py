# app/services/wip_service.py
"""
WIP (Work In Progress) Report Service

Generates WIP reports by fetching open service orders, transforming them
into summary format, and preparing them for PDF generation and email delivery
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

import pandas as pd

from app.infrastructure.excede_client import ExcedeGateway
from app.mappers.service_orders import (
    excede_svsls_to_header_dto,
    excede_svslsitm_to_item_dto,
)
from app.schemas.service_orders import ServiceOrderSummary
from app.services.meta_service import MetaService
from app.services.service_orders_service import ServiceOrdersService


class WIPService:
    """Service for generating WIP (Work In Progress) reports"""

    def __init__(
        self,
        gateway: ExcedeGateway,
        meta: MetaService,
        service_orders: ServiceOrdersService,
    ) -> None:
        self._gateway = gateway
        self._meta = meta
        self._service_orders = service_orders

    def fetch_open_orders_summary(
        self,
        branch_id: str | None = None,
        limit: int = 500,
        fetch_all: bool = False,
    ) -> list[dict[str, Any]]:
        """
        Fetch open service orders as JSON summaries for WIP reporting

        Returns list of dicts compatible with old PullDataToCSV format:
        - Id, DateCreate, DaysSinceUpdate, FleetUntId, Vin, CusName
        - HrsActual, HrsFlat, UniqueEmpIdLbr, AmtSubtotal, AmtParts, AmtLabor
        - BrnId, DateInvoice, SlsTypId

        Args:
            branch_id: Optional branch filter
            limit: Maximum number of results (when fetch_all=False)
            fetch_all: If True, fetch ALL open orders using pagination
        """
        # Get open orders from service
        summaries = self._service_orders.list_open_orders(
            branch_id=branch_id,
            created_from=None,
            limit=limit,
            fetch_all=fetch_all,
        )

        # Transform to WIP format
        rows = []
        for summary in summaries:
            # Filter: Only include non-estimates, non-posted, and no invoice date
            if summary.estimate:
                continue
            if summary.posted:
                continue
            if summary.dates.invoice:
                continue

            # For accurate tech count, we'd need to fetch items, but that's expensive
            # Use a heuristic: if there's labor amount, assume at least 1 tech
            unique_techs = 1 if summary.amounts.labor > 0 else 0

            # Calculate days since update (using created date as proxy)
            days_since = 0
            if summary.dates.created:
                now = datetime.now(timezone.utc)
                days_since = (now - summary.dates.created).days

            row = {
                "Id": summary.sls_id,
                "SlsTypId": summary.type or "",
                "DateCreate": (
                    summary.dates.created.isoformat() if summary.dates.created else ""
                ),
                "DaysSinceUpdate": days_since,
                "FleetUntId": summary.vehicle.fleet_unit_id or "",
                "Vin": summary.vehicle.vin or "",
                "CusName": summary.customer.name or "",
                "HrsActual": summary.hours.actual,
                "HrsFlat": summary.hours.flat,
                "UniqueEmpIdLbr": unique_techs,
                "AmtSubtotal": summary.amounts.subtotal,
                "AmtParts": summary.amounts.parts,
                "AmtLabor": summary.amounts.labor,
                "BrnId": summary.branch.id,
                "DateInvoice": (
                    summary.dates.invoice.isoformat() if summary.dates.invoice else ""
                ),
            }
            rows.append(row)

        return rows

    def fetch_with_accurate_tech_counts(
        self,
        branch_id: str | None = None,
        limit: int = 500,
        fetch_all: bool = False,
    ) -> list[dict[str, Any]]:
        """
        Fetch open orders with accurate tech counts (slower - fetches items)

        This is more accurate but slower as it requires fetching items for each order.
        Use fetch_open_orders_summary() for faster results with estimated tech counts.

        Args:
            branch_id: Optional branch filter
            limit: Maximum number of results (when fetch_all=False)
            fetch_all: If True, fetch ALL open orders using pagination
        """
        # Get basic summaries first
        rows = self.fetch_open_orders_summary(branch_id=branch_id, limit=limit, fetch_all=fetch_all)

        # Now fetch items for each to get accurate tech counts
        for row in rows:
            sls_id = row["Id"]
            try:
                items = self._service_orders.list_items_for_order(sls_id)

                # Count unique techs
                unique_techs = set()
                for item in items:
                    if item.labor_tech_id:
                        unique_techs.add(item.labor_tech_id)

                row["UniqueEmpIdLbr"] = len(unique_techs)

            except Exception:
                # If we fail to get items, keep the estimate
                pass

        return rows

    def transform_to_dataframe(self, rows: list[dict[str, Any]]) -> pd.DataFrame:
        """Convert summary rows to pandas DataFrame"""
        return pd.DataFrame(rows)

    def build_summary_stats(self, df: pd.DataFrame) -> str:
        """Build summary statistics text for email body"""
        if len(df) == 0:
            return "No open service orders."

        n = len(df)
        total_labor = df["AmtLabor"].sum()
        total_parts = df["AmtParts"].sum()
        avg_rev = (total_labor + total_parts) / n
        avg_days = df["DaysSinceUpdate"].mean()
        oldest = df["DaysSinceUpdate"].max()
        zero_tech = (df["UniqueEmpIdLbr"] == 0).sum()
        pct_zero = 100.0 * zero_tech / n

        def money(x):
            try:
                return f"${float(x):,.2f}"
            except Exception:
                return "$0.00"

        lines = [
            f"{'Open ROs:':26s}{n:,}",
            f"{'Labor:':26s}{money(total_labor)}",
            f"{'Parts:':26s}{money(total_parts)}",
            f"{'Avg per RO:':26s}{money(avg_rev)}",
            f"{'Avg Days Since Update:':26s}{avg_days:.1f}",
            f"{'Oldest:':26s}{oldest}d",
            f"{'ROs with 0 tech:':26s}{pct_zero:.1f}%",
        ]
        return "\n".join(lines)

    def generate_branch_stats(
        self, df: pd.DataFrame
    ) -> dict[str, str]:
        """
        Generate statistics for each branch

        Returns dict mapping branch_id -> stats_text
        """
        stats = {}

        # Overall stats
        stats["all"] = self.build_summary_stats(df)

        # Per-branch stats
        for brn_str, group in df.groupby("BrnId"):
            if brn_str:
                stats[str(brn_str)] = self.build_summary_stats(group)

        return stats
