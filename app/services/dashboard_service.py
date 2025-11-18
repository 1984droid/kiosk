# app/services/dashboard_service.py
from __future__ import annotations

from datetime import datetime, timezone, date
from typing import Any

from app.infrastructure.excede_client import ExcedeGateway
from app.schemas.dashboard import (
    DashboardSummary,
    StatusCounts,
    WipDashboard,
    WipRow,
)
from app.mappers.service_orders import (
    excede_svsls_to_header_dto,
    excede_svslsops_to_operation_dto,
    status_label_from_code,
)
WAITING_FOR_PARTS_STATUS_CODES: set[int] = set()

class DashboardService:
    def __init__(self, excede: ExcedeGateway) -> None:
        self._excede = excede

    def get_service_dashboard(
        self,
        branch_id: str | None = None,
    ) -> DashboardSummary:
        # 1) Build WHERE for open ROs
        where_parts = ["Posted eq 0"]
        if branch_id:
            where_parts.append(f'BrnId eq "{branch_id}"')
        where_clause = " and ".join(where_parts)

        # 2) Fetch headers & map to DTOs
        header_rows = self._excede.search_service_order_headers(
            where=where_clause,
            order_by=None,
            limit=500,
        )
        header_dtos = [excede_svsls_to_header_dto(h) for h in header_rows]

        # 3) Basic status buckets using DTO fields
        total_open = len(header_dtos)
        waiting_for_parts = 0   # TODO: refine using header.status or dates
        in_progress = 0         # TODO: refine using header.status / hours
        ready_for_delivery = 0  # TODO: refine using header.status / complete flag

        # Example: treat any non-posted, non-estimate as in-progress for now
        for h in header_dtos:
            if h.posted:
                continue
            # You can key off h.status here once you know your codes
            in_progress += 1

        return DashboardSummary(
            branch_id=branch_id,
            status_counts=StatusCounts(
                total_open=total_open,
                waiting_for_parts=waiting_for_parts,
                in_progress=in_progress,
                ready_for_delivery=ready_for_delivery,
            ),
        )

    def get_department_jobs_dashboard(
        self,
        branch_id: str,
    ) -> DepartmentJobsDashboard:
        """
        Get detailed job progress dashboard for a specific department/branch.
        Shows flatrate vs actual hours and operation completion for each job.
        """
        # 1) Fetch open service orders for this branch (exclude estimates)
        where_clause = f'Posted eq 0 and Estimate eq 0 and BrnId eq "{branch_id}"'
        header_rows = self._excede.search_service_order_headers(
            where=where_clause,
            order_by="DateOpen desc",
            limit=100,  # Most departments have < 20 open jobs
        )

        if not header_rows:
            # No jobs, return empty dashboard
            branches = self._excede.search_branches(where=f'Id eq "{branch_id}"', limit=1)
            branch_name = branches[0].name if branches else None
            return DepartmentJobsDashboard(
                branch_id=branch_id,
                branch_name=branch_name,
                summary=DepartmentSummary(),
                jobs=[],
            )

        # 2) Get branch name
        branches = self._excede.search_branches(where=f'Id eq "{branch_id}"', limit=1)
        branch_name = branches[0].name if branches else None

        # 3) For each job, fetch operations to calculate progress and hours
        jobs: list[JobProgressItem] = []
        total_flat_hours = 0.0
        total_actual_hours = 0.0
        total_completed_ops = 0
        total_ops_count = 0
        total_labor_amt = 0.0

        for header_row in header_rows:
            header_dto = excede_svsls_to_header_dto(header_row)

            # Fetch operations for this job
            ops_where = f'SlsId eq "{header_dto.sls_id}"'
            ops_rows = self._excede.search_service_order_operations(
                where=ops_where,
                limit=50,
            )

            # Calculate operation completion
            total_operations = len(ops_rows)
            completed_operations = sum(1 for op in ops_rows if op.complete)

            # Calculate hours from header (aggregated)
            hours_flat = header_dto.hours_flat
            hours_actual = header_dto.hours_actual
            hours_variance = hours_actual - hours_flat

            # Calculate days open
            days_open = None
            if header_dto.date_open:
                delta = datetime.now(timezone.utc) - header_dto.date_open
                days_open = delta.days

            # Vehicle info
            vehicle_info = None
            if header_dto.unit_id:
                vehicle_info = header_dto.unit_id

            # Completion percentage
            completion_pct = 0.0
            if total_operations > 0:
                completion_pct = (completed_operations / total_operations) * 100

            job_item = JobProgressItem(
                sls_id=header_dto.sls_id,
                customer_name=header_dto.customer_name,
                vehicle_info=vehicle_info,
                hours_flatrate=hours_flat,
                hours_actual=hours_actual,
                hours_variance=hours_variance,
                total_operations=total_operations,
                completed_operations=completed_operations,
                completion_percentage=completion_pct,
                status_code=header_dto.status,
                status_label=status_label_from_code(header_dto.status),
                date_open=header_dto.date_open,
                days_open=days_open,
                amount_labor=header_dto.amount_labor,
                amount_parts=header_dto.amount_parts,
                amount_total=header_dto.amount_subtotal,
            )

            jobs.append(job_item)

            # Accumulate totals
            total_flat_hours += hours_flat
            total_actual_hours += hours_actual
            total_completed_ops += completed_operations
            total_ops_count += total_operations
            total_labor_amt += header_dto.amount_labor

        # 4) Calculate department summary
        efficiency_pct = 0.0
        if total_actual_hours > 0:
            efficiency_pct = (total_flat_hours / total_actual_hours) * 100

        overall_completion = 0.0
        if total_ops_count > 0:
            overall_completion = (total_completed_ops / total_ops_count) * 100

        summary = DepartmentSummary(
            total_jobs=len(jobs),
            total_hours_flatrate=total_flat_hours,
            total_hours_actual=total_actual_hours,
            efficiency_percentage=efficiency_pct,
            completed_operations=total_completed_ops,
            total_operations=total_ops_count,
            overall_completion=overall_completion,
            total_labor_amount=total_labor_amt,
        )

        return DepartmentJobsDashboard(
            branch_id=branch_id,
            branch_name=branch_name,
            summary=summary,
            jobs=jobs,
        )

    def get_service_wip(
            self,
            branch_id: str | None = None,
    ) -> WipDashboard:
        now = datetime.utcnow()
        today = date.today()

        # 1) Get ALL open headers across all branches
        #    (so we can count open WOs per unit across branches).
        where = "Estimate eq 0 and Posted eq 0"
        header_rows = self._excede.search_service_order_headers(
            where=where,
            order_by=None,
            limit=5000,  # tune as needed
        )
        headers = [excede_svsls_to_header_dto(h) for h in header_rows]

        # 2) Build map: unit_id -> open WO count (all branches)
        unit_open_counts: dict[str, int] = {}
        for h in headers:
            if h.unit_id:
                unit_open_counts[h.unit_id] = unit_open_counts.get(h.unit_id, 0) + 1

        # 3) Build WIP rows, optionally filtered by branch
        rows: list[WipRow] = []

        for h in headers:
            if branch_id and (h.branch_id or "").strip() != branch_id:
                continue

            # Last update = date_update if present, else date_create
            last_update_dt = h.date_update or h.date_create
            date_last_update = last_update_dt.date() if last_update_dt else None
            days_since_last_update: int | None
            if date_last_update:
                days_since_last_update = (today - date_last_update).days
            else:
                days_since_last_update = None

            # Promised date (fallback to due, then schedule)
            promised_dt = (
                    h.date_promise
                    or h.date_due
                    or h.date_schedule
            )
            date_promised = promised_dt.date() if promised_dt else None

            waiting_for_parts = bool(
                h.status is not None
                and h.status in WAITING_FOR_PARTS_STATUS_CODES
            )

            rows.append(
                WipRow(
                    work_order=h.sls_id,
                    branch_id=(h.branch_id or "").strip(),
                    unit_id=h.unit_id,
                    vin=h.vin,
                    fleet_unit_id=h.fleet_unit_id,
                    customer_name=h.customer_name,
                    date_created=h.date_create.date() if h.date_create else None,
                    date_last_update=date_last_update,
                    days_since_last_update=days_since_last_update,
                    date_promised=date_promised,
                    actual_hours=h.hours_actual or 0.0,
                    flat_hours=h.hours_flat or 0.0,
                    waiting_for_parts=waiting_for_parts,
                    open_workorders_for_unit=(
                        unit_open_counts.get(h.unit_id, 0) if h.unit_id else 0
                    ),
                )
            )

        return WipDashboard(
            branch_id=branch_id,
            as_of=now,
            rows=rows,
        )