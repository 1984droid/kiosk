# app/services/dashboard_service.py
from __future__ import annotations

from datetime import datetime, timezone, date
from typing import Any
from collections import defaultdict

from app.infrastructure.excede_client import ExcedeGateway
from app.schemas.dashboard import (
    DashboardSummary,
    StatusCounts,
    WipDashboard,
    WipDashboardMetrics,
    WipRow,
)
from app.mappers.service_orders import (
    excede_svsls_to_header_dto,
    excede_svslsops_to_operation_dto,
    excede_svslsitm_to_item_dto,
    status_label_from_code,
)
from app.schemas.labor import (
    WorkOrderLaborSummary,
    OperationLaborSummary,
    LaborPunch,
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
        now = datetime.now(timezone.utc)
        today = date.today()

        # 1) WIP headers: estimate=false & posted=false
        where_headers = "Estimate eq 0 and Posted eq 0"
        header_rows = self._excede.search_service_order_headers(
            where=where_headers,
            order_by=None,
            limit=5000,
        )
        headers = [excede_svsls_to_header_dto(h) for h in header_rows]

        if not headers:
            empty_metrics = WipDashboardMetrics()
            return WipDashboard(branch_id=branch_id, as_of=now, metrics=empty_metrics, rows=[])

        sls_ids = {h.sls_id for h in headers}

        # 2) Open WO counts per UNITID (we keep unit_id internal)
        unit_open_counts: dict[str, int] = {}
        for h in headers:
            if h.unit_id:
                unit_open_counts[h.unit_id] = unit_open_counts.get(h.unit_id, 0) + 1

        # 3) Operations for those WOs
        # Build WHERE clause to fetch only operations for our WIP work orders
        if sls_ids:
            # Create OR condition for all sls_ids
            ops_sls_conditions = " or ".join([f'SlsId eq "{sls_id}"' for sls_id in list(sls_ids)[:100]])  # Limit to avoid huge query
            ops_where = f"({ops_sls_conditions})"
        else:
            ops_where = ""

        op_rows = self._excede.search_service_order_operations(
            where=ops_where,
            order_by=None,
            limit=10000,
        )
        op_dtos = [excede_svslsops_to_operation_dto(o) for o in op_rows]
        ops_by_sls: dict[str, list] = defaultdict(list)
        for op in op_dtos:
            ops_by_sls[op.sls_id].append(op)

        # 4) Items for those WOs (for backorders + emplbr + last update)
        # Build WHERE clause to fetch only items for our WIP work orders
        if sls_ids:
            # Create OR condition for all sls_ids
            sls_conditions = " or ".join([f'SlsId eq "{sls_id}"' for sls_id in list(sls_ids)[:100]])  # Limit to avoid huge query
            items_where = f"({sls_conditions})"
        else:
            items_where = ""

        item_rows = self._excede.search_service_order_items(
            where=items_where,
            order_by=None,
            limit=20000,
        )
        item_dtos = [excede_svslsitm_to_item_dto(i) for i in item_rows]
        items_by_sls: dict[str, list] = defaultdict(list)
        for item in item_dtos:
            items_by_sls[item.sls_id].append(item)

        rows: list[WipRow] = []

        for h in headers:
            if branch_id and (h.branch_id or "").strip() != branch_id:
                continue

            header_ops = ops_by_sls.get(h.sls_id, [])
            header_items = items_by_sls.get(h.sls_id, [])

            # --- last update = max(date_update or date_create) across header/ops/items ---
            candidate_updates: list[datetime] = []

            # header
            if h.date_update or h.date_create:
                candidate_updates.append(h.date_update or h.date_create)

            # ops
            for op in header_ops:
                if op.date_update or op.date_create:
                    candidate_updates.append(op.date_update or op.date_create)

            # items
            for item in header_items:
                if item.date_update or item.date_create:
                    candidate_updates.append(item.date_update or item.date_create)

            last_update_dt: datetime | None
            if candidate_updates:
                last_update_dt = max(candidate_updates)
            else:
                last_update_dt = None

            if last_update_dt:
                date_last_update = last_update_dt.date()
                days_since_last_update = (today - date_last_update).days
            else:
                date_last_update = None
                days_since_last_update = None

            # promised date (same logic you had before)
            promised_dt = h.date_promise or h.date_due or h.date_schedule
            date_promised = promised_dt.date() if promised_dt else None

            # waiting on parts = any backordered items
            waiting_for_parts = any(
                (item.qty_backorder or 0) > 0
                for item in header_items
            )

            # Unique laborers on this work order (from both operations and items)
            labor_ids = set()

            # Add techs from operations (primary tech on each operation)
            for op in header_ops:
                if op.emp_id:
                    labor_ids.add(op.emp_id)

            # Add techs from items (labor punches)
            for item in header_items:
                if item.emp_id_lbr:
                    labor_ids.add(item.emp_id_lbr)

            labor_tech_count = len(labor_ids)

            rows.append(
                WipRow(
                    work_order=h.sls_id,
                    branch_id=(h.branch_id or "").strip(),
                    unit_id=h.unit_id,  # internal only; you don't display this
                    vin=h.vin,
                    fleet_unit_id=h.fleet_unit_id,
                    customer_name=h.customer_name,
                    date_created=h.date_create.date() if h.date_create else None,
                    date_last_update=date_last_update,
                    days_since_last_update=days_since_last_update,
                    date_promised=date_promised,
                    actual_hours=h.hours_actual or 0.0,
                    flat_hours=h.hours_flat or 0.0,
                    labor_tech_count=labor_tech_count,
                    waiting_for_parts=waiting_for_parts,
                    open_workorders_for_unit=(
                        unit_open_counts.get(h.unit_id, 0) if h.unit_id else 0
                    ),
                )
            )

        # 5) Fetch labor punches to calculate live hours (currently punched in workers)
        # Get all item IDs from all WIP jobs
        all_item_ids = [item.id for items in items_by_sls.values() for item in items]

        # Fetch punches for these items
        punches_by_item = {}
        active_tech_ids = set()
        if all_item_ids:
            item_id_conditions = " or ".join([f'ParentItmId eq {item_id}' for item_id in all_item_ids[:500]])
            punch_where = f"({item_id_conditions})"
            punches = self._excede.search_employee_punches(where=punch_where, limit=10000)

            # Group punches by item ID
            for punch in punches:
                parent_id = getattr(punch, 'parent_itm_id', None)
                if parent_id:
                    if parent_id not in punches_by_item:
                        punches_by_item[parent_id] = []
                    punches_by_item[parent_id].append(punch)

                    # Check if this punch is currently active (no end time)
                    end_time = getattr(punch, 'end', None) or getattr(punch, 'date_end', None)
                    if not end_time and punch.emp_id:
                        active_tech_ids.add(punch.emp_id)

        # Calculate live hours for each item (punches with no end time)
        live_hours_by_item = {}
        for item_id, item_punches in punches_by_item.items():
            live_hours = 0.0
            for punch in item_punches:
                end_time = getattr(punch, 'end', None) or getattr(punch, 'date_end', None)
                if not end_time:  # Punch is currently active
                    start_time = getattr(punch, 'start', None) or getattr(punch, 'date_start', None)
                    if start_time:
                        # Ensure both datetimes are timezone-aware for comparison
                        if start_time.tzinfo is None:
                            start_time = start_time.replace(tzinfo=timezone.utc)
                        # Calculate hours from start to now
                        delta = now - start_time
                        live_hours += delta.total_seconds() / 3600
            live_hours_by_item[item_id] = live_hours

        # Update rows with live hours added to actual hours
        for row in rows:
            items_for_wo = items_by_sls.get(row.work_order, [])
            total_live_hours = sum(live_hours_by_item.get(item.id, 0.0) for item in items_for_wo)
            # Add live hours to the actual hours already recorded
            row.actual_hours += total_live_hours

        # Calculate aggregated metrics
        total_flat = sum(r.flat_hours for r in rows)
        total_actual = sum(r.actual_hours for r in rows)
        total_live = sum(live_hours_by_item.values())
        variance = total_actual - total_flat
        efficiency = (total_flat / total_actual * 100) if total_actual > 0 else 0.0

        metrics = WipDashboardMetrics(
            total_jobs=len(rows),
            total_flat_hours=round(total_flat, 1),
            total_actual_hours=round(total_actual, 1),
            total_live_hours=round(total_live, 1),
            variance_hours=round(variance, 1),
            efficiency_percentage=round(efficiency, 1),
            active_techs=len(active_tech_ids),
        )

        # Sort by days until promised date: past due first (negative numbers), then by ascending days
        # Jobs without promised dates go last
        rows.sort(
            key=lambda r: (
                r.date_promised is None,  # No promised date -> last
                (r.date_promised - today).days if r.date_promised else 999999,  # Ascending by days until due
            )
        )

        return WipDashboard(
            branch_id=branch_id,
            as_of=now,
            metrics=metrics,
            rows=rows,
        )
    def get_work_order_labor(self, sls_id: str) -> WorkOrderLaborSummary:
        """
        Detailed labor view for a single work order (RA...).

        Uses:
        - Header (SVSLS) for basic info and flat/actual hours
        - Operations (SVSLSOPS) for grouping
        - Items (SVSLSITM) for labor lines + emp_id_lbr
        - COEMPLBR punches for individual time punches
        """
        # 1) Header
        header_rows = self._excede.search_service_order_headers(
            where=f'SlsId eq "{sls_id}"',
            order_by=None,
            limit=1,
        )
        if not header_rows:
            raise ValueError(f"Work order {sls_id} not found")

        header_dto = excede_svsls_to_header_dto(header_rows[0])

        # 2) Operations
        op_rows = self._excede.search_service_order_operations(
            where=f'SlsId eq "{sls_id}"',
            order_by=None,
            limit=500,
        )
        op_dtos = [excede_svslsops_to_operation_dto(o) for o in op_rows]
        ops_by_id: dict[int, Any] = {op.ops_id: op for op in op_dtos}

        # 3) Items (we'll treat any item with hours_cost or hours_actual as labor)
        item_rows = self._excede.search_service_order_items(
            where=f'SlsId eq "{sls_id}"',
            order_by=None,
            limit=2000,
        )
        item_dtos = [excede_svslsitm_to_item_dto(i) for i in item_rows]

        # Only items that look like labor (tweak this as you learn your data)
        labor_items = [
            item for item in item_dtos
            if (item.hours_actual or item.hours_flat or item.hours_bill)
        ]

        item_ids = [item.id for item in labor_items]

        # 4) Punches, grouped by ParentItmId
        punches_by_item_id = self._excede.get_punches_for_item_ids(item_ids)

        # 5) Build per-operation summaries
        ops_punches: dict[int, list[LaborPunch]] = defaultdict(list)
        ops_techs: dict[int, set[str]] = defaultdict(set)
        ops_minutes: dict[int, int] = defaultdict(int)

        all_tech_ids: set[str] = set()
        total_minutes = 0

        for item in labor_items:
            item_punches = punches_by_item_id.get(item.id, [])

            for p in item_punches:
                emp_id = p.emp_id if not isinstance(p.emp_id, Unset) else None
                emp_name = self._excede.get_employee_name(emp_id)
                upd_id = p.update_emp_id if not isinstance(p.update_emp_id, Unset) else None
                upd_name = self._excede.get_employee_name(upd_id)

                minutes = p.mins_elapsed if not isinstance(p.mins_elapsed, Unset) else 0
                total_minutes += minutes
                ops_minutes[item.ops_id] += minutes

                if emp_id:
                    all_tech_ids.add(emp_id)
                    ops_techs[item.ops_id].add(emp_id)

                punch_model = LaborPunch(
                    punch_id=p.id if not isinstance(p.id, Unset) else 0,
                    item_id=item.id,
                    emp_id=emp_id,
                    emp_name=emp_name,
                    description=None if isinstance(p.des, Unset) else p.des,
                    reason=None if isinstance(p.reason, Unset) else p.reason,
                    start=None if isinstance(p.date_start, Unset) else p.date_start,
                    end=None if isinstance(p.date_end, Unset) else p.date_end,
                    minutes=minutes,
                    hours_type=None if isinstance(p.hrs_typ, Unset) else p.hrs_typ,
                    cost_hours=None if isinstance(p.amt_cost_hrs, Unset) else p.amt_cost_hrs,
                    update_emp_id=upd_id,
                    update_emp_name=upd_name,
                    date_update=None if isinstance(p.date_update, Unset) else p.date_update,
                )
                ops_punches[item.ops_id].append(punch_model)

        operations: list[OperationLaborSummary] = []
        for ops_id, punches in ops_punches.items():
            op = ops_by_id.get(ops_id)
            op_code = op.job_id if op else None
            op_desc = op.condition or op.correction if op else None

            minutes = ops_minutes.get(ops_id, 0)
            hours = minutes / 60.0 if minutes is not None else 0.0
            tech_ids = sorted(ops_techs.get(ops_id, set()))

            operations.append(
                OperationLaborSummary(
                    sls_id=sls_id,
                    ops_id=ops_id,
                    operation_code=op_code,
                    operation_description=op_desc,
                    tech_ids=tech_ids,
                    tech_count=len(tech_ids),
                    total_minutes=minutes,
                    total_hours=hours,
                    punches=punches,
                )
            )

        total_hours = total_minutes / 60.0 if total_minutes else 0.0

        return WorkOrderLaborSummary(
            work_order=sls_id,
            branch_id=header_dto.branch_id or "",
            fleet_unit_id=header_dto.fleet_unit_id,
            unit_id=header_dto.unit_id,
            vin=header_dto.vin,
            customer_name=header_dto.customer_name,
            advisor_id=header_dto.emp_id_writer,
            advisor_name=self._excede.get_employee_name(header_dto.emp_id_writer),
            total_minutes=total_minutes,
            total_hours=total_hours,
            total_flat_hours=header_dto.hours_flat or 0.0,
            total_actual_hours=header_dto.hours_actual or 0.0,
            tech_count=len(all_tech_ids),
            operations=operations,
        )
