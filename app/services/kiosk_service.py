# app/services/kiosk_service.py
"""
Service for computing kiosk dashboard metrics

Generates real-time metrics for shop floor, service desk, and management dashboards.
"""
from __future__ import annotations

import logging
from datetime import datetime, timezone, date, timedelta
from typing import Optional
from collections import defaultdict

from app.infrastructure.excede_client import ExcedeGateway
from app.services.kiosk_config_service import KioskConfigService
from app.schemas.kiosk import (
    ShopPerformanceMetrics,
    TechnicianDailyStats,
    TechnicianDayStats,
    TechnicianCurrentJob,
    TechnicianQueuedJob,
    TechnicianJobProgress,
    TechnicianGridView,
    ServiceWriterMetrics,
    ServiceWritersSummary,
    QualityMetrics,
    FlowMetrics,
    JobBlocker,
    DailyMission,
    TeamStreaks,
    MostImproved,
    ShopFloorDashboard,
    ServiceDeskDashboard,
    ManagementDashboard,
)
from app.mappers.service_orders import (
    excede_svsls_to_header_dto,
    excede_svslsops_to_operation_dto,
    excede_svslsitm_to_item_dto,
)
from excede_sdk.excede_api_client.types import Unset

logger = logging.getLogger(__name__)

# Punch type filtering based on Itm_Typ lookup table:
# 362 = Attendance (clocked hours - total time at work)
# 363 = Break-Time (exclude)
# 364 = Other (exclude)
# 365 = Shop-Floor (actual work hours on specific jobs)
# 381 = Lunch Break (exclude)
ATTENDANCE_PUNCH_TYPE = 362  # For clocked hours (total time at work)
SHOP_FLOOR_PUNCH_TYPE = 365  # For actual hours (work on specific job items)


def _get_attr(obj, attr_name, default=None):
    """Safely get attribute from object, handling Unset and None"""
    val = getattr(obj, attr_name, default)
    if isinstance(val, Unset) or val is None:
        return default
    return val


def _calculate_weekly_stats(emp_id: str, punches: list, completed_items: list, open_items: list, today: date, invoice_date_mapping: dict) -> list[TechnicianDayStats]:
    """
    Calculate daily stats for the current work week (Monday-Sunday) for a technician

    Args:
        emp_id: Employee ID
        punches: All punches for this employee in the current work week
        completed_items: All completed items for this employee in the current work week
        open_items: Open items for this employee (for today's billed hours)
        today: Today's date

    Returns:
        List of TechnicianDayStats for each day, sorted by date
    """
    # Get Monday of the current week (0 = Monday, 6 = Sunday)
    days_since_monday = today.weekday()
    week_start = today - timedelta(days=days_since_monday)

    # Initialize stats for each day
    daily_stats = {}
    for i in range(7):
        day_date = week_start + timedelta(days=i)
        daily_stats[day_date] = {
            'clocked': 0.0,
            'billed': 0.0,
            'on_jobs': 0.0,  # NEW: total time on Shop-Floor (365) punches
        }

    # Calculate clocked hours per day from punches
    # Debug: track punch type counts
    punch_type_counts = {}
    filtered_count = 0

    for punch in punches:
        itm_typ = getattr(punch, 'itm_typ', None)

        # Track punch types for debugging
        if itm_typ not in punch_type_counts:
            punch_type_counts[itm_typ] = 0
        punch_type_counts[itm_typ] += 1

        if itm_typ != ATTENDANCE_PUNCH_TYPE:
            continue  # Only count Attendance (362) punches

        filtered_count += 1

        start = _get_attr(punch, 'date_start', None)
        end = _get_attr(punch, 'date_end', None)

        if not start:
            continue

        # Get the date of this punch
        punch_date = start.date() if hasattr(start, 'date') else start
        if isinstance(punch_date, datetime):
            punch_date = punch_date.date()

        if punch_date not in daily_stats:
            continue

        # Calculate hours for this punch
        if start.tzinfo is None:
            start = start.replace(tzinfo=timezone.utc)

        if end:
            if end.tzinfo is None:
                end = end.replace(tzinfo=timezone.utc)
            hours = (end - start).total_seconds() / 3600
        else:
            # Currently punched in (only applies to today)
            if punch_date == today:
                now = datetime.now(timezone.utc)
                hours = (now - start).total_seconds() / 3600
            else:
                hours = 0.0

        daily_stats[punch_date]['clocked'] += hours

    # Log punch type distribution for debugging
    if punch_type_counts:
        logger.debug(f"Emp {emp_id} punch types: {punch_type_counts}, filtered attendance punches: {filtered_count}")

    # Calculate job hours per day from Shop-Floor (365) punches
    shop_floor_count = 0

    for punch in punches:
        itm_typ = getattr(punch, 'itm_typ', None)
        if itm_typ != SHOP_FLOOR_PUNCH_TYPE:
            continue  # Only count Shop-Floor punches

        shop_floor_count += 1

        start = _get_attr(punch, 'date_start', None)
        end = _get_attr(punch, 'date_end', None)

        if not start:
            continue

        punch_date = start.date() if hasattr(start, 'date') else start
        if isinstance(punch_date, datetime):
            punch_date = punch_date.date()

        if punch_date not in daily_stats:
            continue

        if start.tzinfo is None:
            start = start.replace(tzinfo=timezone.utc)

        if end:
            if end.tzinfo is None:
                end = end.replace(tzinfo=timezone.utc)
            hours = (end - start).total_seconds() / 3600
        else:
            # Currently punched in on a job (only applies to today)
            if punch_date == today:
                now = datetime.now(timezone.utc)
                hours = (now - start).total_seconds() / 3600
            else:
                hours = 0.0

        daily_stats[punch_date]['on_jobs'] += hours

    if shop_floor_count > 0:
        logger.debug(f"Emp {emp_id} processed {shop_floor_count} shop-floor punches for on_jobs time")

    # Calculate billed hours per day from completed items
    # Use date_update to credit the technician for the day they completed it
    completed_count = 0
    for item in completed_items:
        # Use date_update to determine which day to credit this completion
        date_update = _get_attr(item, 'date_update')
        if not date_update:
            # Fallback to invoice date if no date_update
            sls_id = _get_attr(item, 'sls_id')
            if sls_id and sls_id in invoice_date_mapping:
                date_update = invoice_date_mapping[sls_id]

        if not date_update:
            continue

        # Get the date this item was completed/updated
        complete_date = date_update.date() if hasattr(date_update, 'date') else date_update
        if isinstance(complete_date, datetime):
            complete_date = complete_date.date()

        if complete_date not in daily_stats:
            continue

        # Add billed hours (hrs_bill = what we actually charged the customer)
        hrs_bill = float(_get_attr(item, 'hrs_bill', 0))
        daily_stats[complete_date]['billed'] += hrs_bill
        completed_count += 1

    if completed_count > 0:
        logger.debug(f"Added {completed_count} completed items to billed hours for emp {emp_id}")

    # NOTE: We do NOT add open items to today's billed hours in the daily chart
    # Open items represent work in progress, not completed work
    # They are shown separately in the "queued jobs" section
    # Only completed/invoiced items should appear in the daily efficiency bars

    # Convert to TechnicianDayStats list
    result = []
    for day_date in sorted(daily_stats.keys()):
        stats = daily_stats[day_date]
        efficiency = (stats['billed'] / stats['clocked'] * 100) if stats['clocked'] > 0 else 0.0
        hours_on_jobs = stats.get('on_jobs', 0.0)
        non_job_time = max(0.0, stats['clocked'] - hours_on_jobs)

        result.append(TechnicianDayStats(
            date=day_date,
            hours_clocked=round(stats['clocked'], 2),
            hours_billed=round(stats['billed'], 2),
            efficiency_pct=round(efficiency, 1),
            hours_on_jobs=round(hours_on_jobs, 2),
            non_job_time=round(non_job_time, 2),
        ))

    return result


def _calculate_weekly_job_progress(
    emp_id: str,
    punches_week: list,
    items_week: list,  # Both open and completed items
    headers_cache: dict,
    operations_cache: dict,
    gateway: ExcedeGateway,
    invoice_date_mapping: dict,
    today: date
) -> tuple[list[TechnicianJobProgress], dict]:
    """
    Calculate job-level (operation-level) progress for this tech for the current work week

    Container = hrs_flat from items (estimated hours, default 2.0 if missing)
    Fill = Actual hours from Shop-Floor (365) punches on those items
    Ratio = actual / flat

    Returns:
        Tuple of (job_progress_list, metrics_dict)
    """
    now = datetime.now(timezone.utc)
    # Get Monday of the current week
    days_since_monday = today.weekday()
    week_start = today - timedelta(days=days_since_monday)

    # Group items by (sls_id, ops_id) to aggregate at OPERATION level
    jobs_dict = defaultdict(list)  # key: (sls_id, ops_id), value: list of items
    for item in items_week:
        sls_id = _get_attr(item, 'sls_id')
        ops_id = _get_attr(item, 'ops_id')
        if sls_id and ops_id:
            key = (sls_id, ops_id)
            jobs_dict[key].append(item)

    # Group punches by (sls_id, ops_id) and calculate actual hours from Shop-Floor (365) punches
    punches_by_job = defaultdict(list)
    actual_hours_by_job = defaultdict(float)

    # Debug counters
    shop_floor_punch_count = 0
    matched_punch_count = 0

    for punch in punches_week:
        # Only count Shop-Floor (365) punches for actual work hours on specific jobs
        itm_typ = getattr(punch, 'itm_typ', None)
        if itm_typ != SHOP_FLOOR_PUNCH_TYPE:
            continue  # Skip non-shop-floor punches

        shop_floor_punch_count += 1

        parent_itm_id = _get_attr(punch, 'parent_itm_id')
        if not parent_itm_id:
            continue

        # Find which job (operation) this punch belongs to
        for (sls_id, ops_id), items in jobs_dict.items():
            for item in items:
                if _get_attr(item, 'id') == parent_itm_id:
                    matched_punch_count += 1
                    punches_by_job[(sls_id, ops_id)].append(punch)

                    # Calculate actual hours for this punch
                    start = _get_attr(punch, 'date_start')
                    end = _get_attr(punch, 'date_end')

                    if start:
                        if start.tzinfo is None:
                            start = start.replace(tzinfo=timezone.utc)

                        if end:
                            if end.tzinfo is None:
                                end = end.replace(tzinfo=timezone.utc)
                            hours = (end - start).total_seconds() / 3600
                        else:
                            # Currently punched in
                            punch_date = start.date() if hasattr(start, 'date') else start
                            if isinstance(punch_date, datetime):
                                punch_date = punch_date.date()
                            if punch_date == today:
                                hours = (now - start).total_seconds() / 3600
                            else:
                                hours = 0.0

                        actual_hours_by_job[(sls_id, ops_id)] += hours
                    break
            else:
                continue
            break

    # Log shop-floor punch stats
    logger.debug(f"Emp {emp_id}: {shop_floor_punch_count} shop-floor punches, {matched_punch_count} matched to items")

    # Build job progress list at OPERATION level
    job_progress_list = []
    total_flat_hours = 0.0
    total_actual_hours = 0.0
    completed_count = 0

    for (sls_id, ops_id), items in jobs_dict.items():
        # Get flat hours (container) from items - default to 2.0 if missing
        total_hrs_flat = sum(float(_get_attr(item, 'hrs_flat', 0)) for item in items)
        if total_hrs_flat == 0.0:
            total_hrs_flat = 2.0  # Default container size

        is_complete = all(bool(_get_attr(item, 'complete', 0)) for item in items)

        # Get actual hours (fill) from Shop-Floor (365) punches
        hrs_actual = actual_hours_by_job.get((sls_id, ops_id), 0.0)

        # Get header info
        header = headers_cache.get(sls_id)
        customer_name = _get_attr(header, 'cus_name') if header else None
        vehicle_info = _get_attr(header, 'unt_id') if header else None

        # Get operation info for CONDITION (better than item description)
        operation = operations_cache.get((sls_id, ops_id))
        if not operation:
            ops_rows = gateway.search_service_order_operations(
                where=f'SlsId eq "{sls_id}" and OpsId eq {ops_id}',
                limit=1,
            )
            operation = ops_rows[0] if ops_rows else None
            if operation:
                operations_cache[(sls_id, ops_id)] = operation

        # Use operation's condition (customer complaint/concern)
        condition = _get_attr(operation, 'condition') if operation else None

        # Count punches for this job
        job_punches = punches_by_job.get((sls_id, ops_id), [])
        total_punches = len(job_punches)

        # Determine completion date
        date_completed = None
        if is_complete and sls_id in invoice_date_mapping:
            invoice_date = invoice_date_mapping[sls_id]
            date_completed = invoice_date.date() if hasattr(invoice_date, 'date') else invoice_date
            if isinstance(date_completed, datetime):
                date_completed = date_completed.date()

        # Find earliest punch date as start date
        date_started = None
        if job_punches:
            earliest_punch = min(job_punches, key=lambda p: _get_attr(p, 'date_start', datetime.max))
            start_dt = _get_attr(earliest_punch, 'date_start')
            if start_dt:
                date_started = start_dt.date() if hasattr(start_dt, 'date') else start_dt
                if isinstance(date_started, datetime):
                    date_started = date_started.date()

        job_progress = TechnicianJobProgress(
            sls_id=sls_id,
            ops_id=ops_id,
            description=None,  # Not used - using complaint instead
            complaint=condition,  # Operation's condition field
            customer_name=customer_name,
            vehicle_info=vehicle_info,
            hrs_flat=round(total_hrs_flat, 2),  # Container = estimated hours (default 2.0)
            hrs_actual=round(hrs_actual, 2),  # Fill = actual hours from Shop-Floor (365) punches
            total_punches=total_punches,
            is_complete=is_complete,
            date_started=date_started,
            date_completed=date_completed,
        )

        job_progress_list.append(job_progress)

        total_flat_hours += total_hrs_flat
        total_actual_hours += hrs_actual
        if is_complete:
            completed_count += 1

    # Calculate metrics based on actual vs flat
    avg_completion_pct = 0.0
    if job_progress_list:
        # Completion % = actual / flat
        total_completion = sum((min(j.hrs_actual / j.hrs_flat * 100, 200) if j.hrs_flat > 0 else 0) for j in job_progress_list)
        avg_completion_pct = total_completion / len(job_progress_list)

    # Speed rating = actual / flat (how much time spent vs estimate)
    speed_rating = total_actual_hours / total_flat_hours if total_flat_hours > 0 else 0.0

    metrics = {
        'jobs_completed_this_week': completed_count,
        'avg_job_completion_pct': round(avg_completion_pct, 1),
        'speed_rating': round(speed_rating, 2),  # actual/flat ratio
    }

    # Sort jobs: incomplete first (by start date desc), then completed last (by completion date desc)
    # This puts active/in-progress jobs at the top, and finished jobs at the bottom
    incomplete_jobs = [j for j in job_progress_list if not j.is_complete]
    completed_jobs = [j for j in job_progress_list if j.is_complete]

    # Sort incomplete by start date (most recent first)
    incomplete_jobs.sort(key=lambda j: j.date_started or date.min, reverse=True)

    # Sort completed by completion date (most recent first)
    completed_jobs.sort(key=lambda j: j.date_completed or date.min, reverse=True)

    # Combine: incomplete first, then completed
    job_progress_list = incomplete_jobs + completed_jobs
    # Note: Job limit will be determined dynamically based on tech count in get_technician_grid
    # For now, return all jobs and let the caller decide the limit

    return job_progress_list, metrics


def _calculate_trend_metrics(week_stats: list[TechnicianDayStats], week_jobs: list, today: date) -> dict:
    """
    Calculate impressive trend and power metrics from weekly stats

    Returns dict with all the metrics that will make technicians look like rockstars!
    """
    if not week_stats:
        return {
            'avg_efficiency_last_7_days': 0.0,
            'best_day_efficiency': 0.0,
            'best_day_date': None,
            'total_hours_billed_this_week': 0.0,
            'total_hours_clocked_this_week': 0.0,
            'days_worked_this_week': 0,
            'avg_daily_efficiency': 0.0,
            'consistency_score': 0.0,
            'improvement_rate': 0.0,
            'jobs_in_progress': 0,
            'avg_job_time': 0.0,
            'fastest_job_time': 0.0,
        }

    # Basic calculations
    total_efficiency = sum(day.efficiency_pct for day in week_stats)
    total_billed = sum(day.hours_billed for day in week_stats)
    total_clocked = sum(day.hours_clocked for day in week_stats)
    avg_efficiency = total_efficiency / len(week_stats) if week_stats else 0.0

    # Days actually worked (days with > 0 clocked hours)
    days_worked = sum(1 for day in week_stats if day.hours_clocked > 0)

    # Average daily efficiency for days worked
    worked_days_efficiency = [day.efficiency_pct for day in week_stats if day.hours_clocked > 0]
    avg_daily_efficiency = sum(worked_days_efficiency) / len(worked_days_efficiency) if worked_days_efficiency else 0.0

    # Consistency score (inverse of standard deviation, normalized to 0-100)
    # Lower std dev = more consistent = higher score
    consistency_score = 0.0
    if len(worked_days_efficiency) > 1:
        mean_eff = sum(worked_days_efficiency) / len(worked_days_efficiency)
        variance = sum((x - mean_eff) ** 2 for x in worked_days_efficiency) / len(worked_days_efficiency)
        std_dev = variance ** 0.5
        # Normalize: perfect consistency (0 std) = 100, high variance = lower score
        consistency_score = max(0, 100 - std_dev)

    # Improvement rate (linear regression slope of efficiency over the week)
    improvement_rate = 0.0
    if len(worked_days_efficiency) > 1:
        # Simple slope calculation: (last - first) / days
        first_eff = worked_days_efficiency[0]
        last_eff = worked_days_efficiency[-1]
        improvement_rate = last_eff - first_eff

    # Find best day
    best_day = max(week_stats, key=lambda d: d.efficiency_pct)

    # Job metrics
    jobs_in_progress = sum(1 for job in week_jobs if not job.is_complete)
    completed_jobs = [job for job in week_jobs if job.is_complete]

    avg_job_time = 0.0
    fastest_job_time = 0.0
    if completed_jobs:
        job_times = [job.hrs_actual for job in completed_jobs if job.hrs_actual > 0]
        if job_times:
            avg_job_time = sum(job_times) / len(job_times)
            fastest_job_time = min(job_times)

    return {
        'avg_efficiency_last_7_days': round(avg_efficiency, 1),
        'best_day_efficiency': round(best_day.efficiency_pct, 1),
        'best_day_date': best_day.date,
        'total_hours_billed_this_week': round(total_billed, 1),
        'total_hours_clocked_this_week': round(total_clocked, 1),
        'days_worked_this_week': days_worked,
        'avg_daily_efficiency': round(avg_daily_efficiency, 1),
        'consistency_score': round(consistency_score, 1),
        'improvement_rate': round(improvement_rate, 1),
        'jobs_in_progress': jobs_in_progress,
        'avg_job_time': round(avg_job_time, 2),
        'fastest_job_time': round(fastest_job_time, 2),
    }


class KioskService:
    """Main service for kiosk dashboard metrics"""

    def __init__(self, gateway: ExcedeGateway, config_service: KioskConfigService):
        self._gateway = gateway
        self._config = config_service

    # ================================================================
    # SHOP-WIDE PERFORMANCE (SCOREBOARD)
    # ================================================================

    def get_shop_performance(self, branch_id: Optional[str] = None) -> ShopPerformanceMetrics:
        """Get shop-wide performance metrics for the day"""
        now = datetime.now(timezone.utc)
        today = date.today()

        # Get targets
        targets = self._config.get_branch_targets(branch_id or "DEFAULT")

        # Build WHERE clause for today's completed jobs
        # Completed = has invoice date today, exclude estimates
        # Use proper date range format per API documentation
        tomorrow = today + timedelta(days=1)
        where_completed = f'DateInvoice >= "{today.isoformat()}" and DateInvoice < "{tomorrow.isoformat()}" and Estimate eq 0'
        if branch_id:
            where_completed += f' and BrnId eq "{branch_id}"'

        today_completed = self._gateway.search_service_order_headers(
            where=where_completed,
            limit=500,
        )

        # Count vehicles completed
        vehicles_completed = len(today_completed)

        # Sum billable hours from completed jobs
        billable_hours_today = sum(
            float(_get_attr(h, 'hrs_bill', 0)) for h in today_completed
        )

        # On-time delivery calculation
        jobs_on_time = 0
        jobs_with_promise = 0
        for h in today_completed:
            # Check if promised date exists
            promise_date = _get_attr(h, 'date_promise')
            invoice_date = _get_attr(h, 'date_invoice')

            if promise_date and invoice_date:
                jobs_with_promise += 1
                # On-time if invoiced on or before promise date
                promise_dt = promise_date.date() if hasattr(promise_date, 'date') else promise_date
                invoice_dt = invoice_date.date() if hasattr(invoice_date, 'date') else invoice_date
                if invoice_dt <= promise_dt:
                    jobs_on_time += 1

        on_time_pct = (jobs_on_time / jobs_with_promise * 100) if jobs_with_promise > 0 else 0.0

        # Backlog: all open jobs
        where_open = "Posted eq 0 and Estimate eq 0"
        if branch_id:
            where_open += f' and BrnId eq "{branch_id}"'

        open_headers = self._gateway.search_service_order_headers(
            where=where_open,
            limit=1000,
            fetch_all=True,
        )

        jobs_in_queue = len(open_headers)
        hours_in_queue = sum(float(_get_attr(h, 'hrs_flat', 0)) for h in open_headers)

        # Past due jobs
        jobs_past_due = 0
        for h in open_headers:
            promise_date = _get_attr(h, 'date_promise')
            if promise_date:
                promise_dt = promise_date.date() if hasattr(promise_date, 'date') else promise_date
                if promise_dt < today:
                    jobs_past_due += 1

        # Active techs: get all employees in this branch who are currently punched in
        techs_clocked_in = self._get_clocked_in_tech_count(branch_id)

        # Techs at target: we'll calculate this properly in the technician view
        # For now, placeholder
        techs_at_target = 0

        return ShopPerformanceMetrics(
            branch_id=branch_id,
            as_of=now,
            vehicles_completed_today=vehicles_completed,
            vehicles_target_today=targets.daily_vehicles_target,
            vehicles_completion_pct=(vehicles_completed / targets.daily_vehicles_target * 100) if targets.daily_vehicles_target > 0 else 0.0,
            billable_hours_today=round(billable_hours_today, 1),
            hours_target_today=targets.daily_hours_target,
            hours_completion_pct=(billable_hours_today / targets.daily_hours_target * 100) if targets.daily_hours_target > 0 else 0.0,
            jobs_completed_today=len(today_completed),
            jobs_on_time_today=jobs_on_time,
            on_time_delivery_pct=round(on_time_pct, 1),
            on_time_target_pct=targets.on_time_delivery_target_pct,
            jobs_in_queue=jobs_in_queue,
            hours_in_queue=round(hours_in_queue, 1),
            jobs_past_due=jobs_past_due,
            techs_clocked_in=techs_clocked_in,
            techs_at_target=techs_at_target,  # Will update in technician view
        )

    def _get_clocked_in_tech_count(self, branch_id: Optional[str]) -> int:
        """Count techs currently clocked in (excluding lunch/break)"""
        # OPTIMIZED: Get employees first (filtered by branch), then query their punches
        where_emp = ""
        if branch_id:
            where_emp = f'BrnId eq "{branch_id}"'

        employees = self._gateway.search_employees(where=where_emp, limit=500)
        employee_ids = [emp.id for emp in employees]

        if not employee_ids:
            return 0

        # Build WHERE clause for punches: DateEnd eq null and (EmpId eq "E1" or EmpId eq "E2" ...)
        # Split into chunks to avoid query length limits
        active_tech_ids = set()
        chunk_size = 50
        for i in range(0, len(employee_ids), chunk_size):
            chunk = employee_ids[i:i + chunk_size]
            emp_where_parts = [f'EmpId eq "{emp_id}"' for emp_id in chunk]
            emp_where = " or ".join(emp_where_parts)
            where_punches = f"DateEnd eq null and ({emp_where})"

            punches = self._gateway.search_employee_punches(
                where=where_punches,
                limit=500,
            )

            # Filter by status (exclude lunch/break)
            for punch in punches:
                emp_id = punch.emp_id
                itm_typ = getattr(punch, 'itm_typ', None)

                if emp_id and itm_typ == ATTENDANCE_PUNCH_TYPE:
                    active_tech_ids.add(emp_id)

        return len(active_tech_ids)

    # ================================================================
    # TECHNICIAN VIEW (GRID)
    # ================================================================

    def get_technician_grid(self, branch_id: Optional[str] = None, page: int = 1, page_size: int = 12) -> TechnicianGridView:
        """Get grid of all technicians with their daily stats (paginated)"""
        now = datetime.now(timezone.utc)
        today = date.today()

        # Get all employees in the branch
        where_emp = ""
        if branch_id:
            where_emp = f'BrnId eq "{branch_id}"'

        employees = self._gateway.search_employees(where=where_emp, limit=500)

        # Get targets
        targets = self._config.get_branch_targets(branch_id or "DEFAULT")

        # Extract employee IDs for filtering punches
        employee_ids = [emp.id for emp in employees]
        logger.debug(f"Found {len(employee_ids)} employees in branch {branch_id or 'ALL'}")

        # Get punches for the current work week (Monday through today) for ONLY the employees in this branch
        # Calculate start of week (Monday of current week)
        days_since_monday = today.weekday()
        week_start = today - timedelta(days=days_since_monday)

        # Fetch punches in batches per employee to avoid hitting limits
        punches_week = []
        if employee_ids:
            # Build WHERE clause for employees: EmpId eq "E1" or EmpId eq "E2" or ...
            # Split into chunks of 50 to avoid query length limits
            chunk_size = 50
            for i in range(0, len(employee_ids), chunk_size):
                chunk = employee_ids[i:i + chunk_size]
                emp_where_parts = [f'EmpId eq "{emp_id}"' for emp_id in chunk]
                emp_where = " or ".join(emp_where_parts)
                where_punches = f'DateStart >= "{week_start.isoformat()}" and ({emp_where})'

                logger.debug(f"Fetching punches for employee chunk {i//chunk_size + 1}/{(len(employee_ids) + chunk_size - 1)//chunk_size}")
                chunk_punches = self._gateway.search_employee_punches(where=where_punches, limit=5000)
                punches_week.extend(chunk_punches)

        logger.debug(f"Fetched {len(punches_week)} total punches for {len(employee_ids)} employees")

        # Group punches by emp_id and by date
        punches_by_emp = defaultdict(list)
        for p in punches_week:
            if p.emp_id:
                punches_by_emp[p.emp_id].append(p)

        # Get all open work items assigned to techs in THIS BRANCH
        # OPTIMIZED: Query by employee IDs to avoid fetching items for all branches
        open_items = []
        if employee_ids:
            # Split into chunks to avoid query length limits
            chunk_size = 50
            for i in range(0, len(employee_ids), chunk_size):
                chunk = employee_ids[i:i + chunk_size]
                emp_where_parts = [f'EmpIdLbr eq "{emp_id}"' for emp_id in chunk]
                emp_where = " or ".join(emp_where_parts)
                where_open_items = f"Complete eq 0 and ({emp_where})"

                chunk_items = self._gateway.search_service_order_items(where=where_open_items, limit=10000)

                # Filter out items from estimates (sls_id starting with "ES")
                # Can't filter in WHERE clause as items table doesn't have Estimate field
                filtered_items = [
                    item for item in chunk_items
                    if not (_get_attr(item, 'sls_id', '') or '').startswith('ES')
                ]
                open_items.extend(filtered_items)

        # Get completed items from this week based on DateUpdate (when tech finished the work)
        # We credit techs based on when they completed the work, not when it was invoiced
        tomorrow = today + timedelta(days=1)
        where_completed_items = f'DateUpdate >= "{week_start.isoformat()}" and DateUpdate < "{tomorrow.isoformat()}" and Complete eq 1 and EmpIdLbr ne null'

        logger.info(f"Fetching completed items with WHERE: {where_completed_items}")
        completed_items_week = self._gateway.search_service_order_items(where=where_completed_items, limit=10000)
        logger.info(f"Found {len(completed_items_week)} completed items for the week")

        # Filter out items from estimates (sls_id starting with "ES")
        completed_items_week = [
            item for item in completed_items_week
            if not (_get_attr(item, 'sls_id', '') or '').startswith('ES')
        ]

        # Get unique sls_ids to fetch invoice dates (for fallback if date_update is missing)
        completed_sls_ids = list(set([_get_attr(item, 'sls_id') for item in completed_items_week if _get_attr(item, 'sls_id')]))

        # Fetch headers to get invoice dates (for mapping purposes)
        completed_headers = []
        if completed_sls_ids:
            where_parts = [f'Id eq "{sls_id}"' for sls_id in completed_sls_ids]
            where_headers = " or ".join(where_parts)
            completed_headers = self._gateway.search_service_order_headers(where=where_headers, limit=len(completed_sls_ids) + 10)

        # Create mapping of sls_id -> invoice_date (fallback for items without date_update)
        invoice_date_by_sls_id = {}
        for header in completed_headers:
            sls_id = _get_attr(header, 'id')
            invoice_date = _get_attr(header, 'date_invoice')
            if sls_id and invoice_date:
                invoice_date_by_sls_id[sls_id] = invoice_date

        # Group completed items by tech
        completed_items_by_tech = defaultdict(list)
        for item in completed_items_week:
            emp_id = _get_attr(item, 'emp_id_lbr')
            if emp_id:
                completed_items_by_tech[emp_id].append(item)

        # OPTIMIZATION: Pre-fetch all unique headers to avoid duplicate queries
        # AND filter by branch at the same time
        unique_sls_ids = set()
        for item in open_items:
            sls_id = _get_attr(item, 'sls_id', '')
            if sls_id and not sls_id.startswith('ES'):
                unique_sls_ids.add(sls_id)

        # Batch fetch all headers at once
        headers_cache = {}
        operations_cache = {}  # Cache for operations: key = (sls_id, ops_id)
        if unique_sls_ids:
            logger.debug(f"Batch fetching {len(unique_sls_ids)} unique service order headers")
            # Build WHERE clause: Id eq "RO1" or Id eq "RO2" or ...
            where_parts = [f'Id eq "{sls_id}"' for sls_id in unique_sls_ids]
            where_clause = " or ".join(where_parts)

            # Add branch filter to headers query
            if branch_id:
                where_clause = f"({where_clause}) and BrnId eq \"{branch_id}\""

            try:
                all_headers = self._gateway.search_service_order_headers(
                    where=where_clause,
                    limit=len(unique_sls_ids) + 10,  # Add buffer
                )
                for header in all_headers:
                    header_id = _get_attr(header, 'id', '')
                    if header_id:
                        headers_cache[header_id] = header
                logger.debug(f"Cached {len(headers_cache)} headers")
            except Exception as e:
                logger.warning(f"Failed to batch fetch headers: {e}. Falling back to individual queries.")

        # Filter items to only those in the selected branch
        # Use TWO methods for robust filtering:
        # 1. Check if sls_id is in headers_cache (fetched with branch filter)
        # 2. ALSO check sls_id pattern: RA{branch_id}{numbers}
        if branch_id:
            def is_branch_item(item):
                sls_id = _get_attr(item, 'sls_id', '')
                if not sls_id:
                    return False

                # Method 1: Check headers cache (most reliable)
                if sls_id in headers_cache:
                    return True

                # Method 2: Parse sls_id pattern as fallback
                # Format: RA{branch_id}{numbers} e.g., RA140001234, RA170000123
                if sls_id.startswith('RA'):
                    # Extract the branch part after "RA"
                    # Branch IDs are 3 digits: 130, 140, 170, 190, etc.
                    id_part = sls_id[2:]  # Remove "RA"
                    if len(id_part) >= 3:
                        # Check if starts with the branch_id
                        if id_part.startswith(branch_id):
                            return True

                return False

            open_items = [item for item in open_items if is_branch_item(item)]

        # Group items by tech
        items_by_tech = defaultdict(list)
        for item in open_items:
            emp_id = item.emp_id_lbr
            if emp_id:
                items_by_tech[emp_id].append(item)

        # For each employee, calculate stats
        technicians = []
        total_efficiency = 0.0
        techs_at_target_count = 0

        for emp in employees:
            emp_id = emp.id
            emp_name = self._gateway.get_employee_name(emp_id) or emp_id

            emp_punches = punches_by_emp.get(emp_id, [])
            emp_items = items_by_tech.get(emp_id, [])

            # FILTER: Only show techs that have assigned work items (EmpIdLbr)
            # This filters out office staff, managers, and anyone without assigned labor
            # They must have items assigned to them, not just punches
            if not emp_items:
                continue

            # Calculate hours clocked today (sum of all punch durations)
            hours_clocked = 0.0
            current_punch = None

            for punch in emp_punches:
                itm_typ = getattr(punch, 'itm_typ', None)
                if itm_typ != ATTENDANCE_PUNCH_TYPE:
                    continue  # Only count Attendance (362) punches

                start = _get_attr(punch, 'date_start', None)
                end = _get_attr(punch, 'date_end', None)

                if start:
                    if start.tzinfo is None:
                        start = start.replace(tzinfo=timezone.utc)

                    if end:
                        if end.tzinfo is None:
                            end = end.replace(tzinfo=timezone.utc)
                        hours_clocked += (end - start).total_seconds() / 3600
                    else:
                        # Currently punched in
                        hours_clocked += (now - start).total_seconds() / 3600
                        current_punch = punch

            # Calculate billable hours today (only completed items invoiced today)
            # Get completed items for this tech that were completed/invoiced TODAY
            emp_completed_items = completed_items_by_tech.get(emp_id, [])
            hours_billable = 0.0
            for item in emp_completed_items:
                # Check if this item was completed today
                sls_id = _get_attr(item, 'sls_id')
                if sls_id and sls_id in invoice_date_by_sls_id:
                    invoice_date = invoice_date_by_sls_id[sls_id]
                    invoice_day = invoice_date.date() if hasattr(invoice_date, 'date') else invoice_date
                    if isinstance(invoice_day, datetime):
                        invoice_day = invoice_day.date()
                    if invoice_day == today:
                        hours_billable += float(_get_attr(item, 'hrs_bill', 0))

            # Current job (if punched in)
            # Look for active Shop-Floor (365) punch with parent_itm_id
            current_job = None
            shop_floor_punch = None

            # Find active Shop-Floor punch (type 365) for this tech
            for punch in emp_punches:
                itm_typ = getattr(punch, 'itm_typ', None)
                if itm_typ == SHOP_FLOOR_PUNCH_TYPE:  # Shop-Floor punch (365)
                    end = _get_attr(punch, 'date_end', None)
                    if not end:  # No end time = currently active
                        shop_floor_punch = punch
                        break

            if shop_floor_punch:
                # Find the item they're currently working on
                parent_itm_id = _get_attr(shop_floor_punch, 'parent_itm_id')
                if parent_itm_id:
                    # Find this item
                    current_item = next((i for i in emp_items if _get_attr(i, 'id') == parent_itm_id), None)
                    if current_item:
                        # Get header info
                        sls_id = _get_attr(current_item, 'sls_id', '')
                        ops_id = _get_attr(current_item, 'ops_id', 0)

                        # Use cached header if available
                        header = headers_cache.get(sls_id)
                        if not header:
                            # Fallback to individual query if not in cache
                            header_rows = self._gateway.search_service_order_headers(
                                where=f'Id eq "{sls_id}"',
                                limit=1,
                            )
                            header = header_rows[0] if header_rows else None

                        # Get operation status
                        ops_rows = self._gateway.search_service_order_operations(
                            where=f'SlsId eq "{sls_id}" and OpsId eq {ops_id}',
                            limit=1,
                        )
                        operation = ops_rows[0] if ops_rows else None
                        status_label = None
                        if operation:
                            status_code = _get_attr(operation, 'status')
                            status_label = self._gateway.get_status_label(status_code, "SO_STATUS")

                        # Hours on this task (use shop_floor_punch start time)
                        punch_start = _get_attr(shop_floor_punch, 'start') or _get_attr(shop_floor_punch, 'date_start')
                        if punch_start and punch_start.tzinfo is None:
                            punch_start = punch_start.replace(tzinfo=timezone.utc)
                        hours_on_task = (now - punch_start).total_seconds() / 3600 if punch_start else 0.0

                        current_job = TechnicianCurrentJob(
                            sls_id=sls_id,
                            ops_id=ops_id,
                            item_id=_get_attr(current_item, 'id', 0),
                            description=_get_attr(current_item, 'des') or _get_attr(current_item, 'description'),
                            customer_name=_get_attr(header, 'cus_name') if header else None,
                            vehicle_info=_get_attr(header, 'unt_id') if header else None,
                            status_label=status_label,
                            hours_on_task=round(hours_on_task, 2),
                            hours_estimated=float(_get_attr(current_item, 'hrs_flat', 0)),
                        )

            # Queued jobs (incomplete items assigned to this tech, not currently being worked on)
            queued_jobs = []
            queued_hours = 0.0

            for item in emp_items:
                # Skip the current job
                item_id = _get_attr(item, 'id')
                if current_job and item_id == current_job.item_id:
                    continue

                # Get header info for priority sorting
                sls_id = _get_attr(item, 'sls_id', '')
                ops_id = _get_attr(item, 'ops_id', 0)

                # Use cached header if available
                header = headers_cache.get(sls_id)
                if not header:
                    # Fallback to individual query if not in cache
                    header_rows = self._gateway.search_service_order_headers(
                        where=f'Id eq "{sls_id}"',
                        limit=1,
                    )
                    header = header_rows[0] if header_rows else None

                # Priority: past-due jobs first
                priority = 0
                if header:
                    promise_date = _get_attr(header, 'date_promise')
                    if promise_date:
                        promise_dt = promise_date.date() if hasattr(promise_date, 'date') else promise_date
                        if promise_dt < today:
                            priority = 1  # High priority (past due)

                estimated_hours = float(_get_attr(item, 'hrs_flat', 0))
                queued_hours += estimated_hours

                queued_jobs.append(TechnicianQueuedJob(
                    sls_id=sls_id,
                    ops_id=ops_id,
                    description=_get_attr(item, 'des') or _get_attr(item, 'description'),
                    customer_name=_get_attr(header, 'cus_name') if header else None,
                    vehicle_info=_get_attr(header, 'unt_id') if header else None,
                    estimated_hours=estimated_hours,
                    priority=priority,
                ))

            # Sort queued jobs by priority (lower = higher priority)
            queued_jobs.sort(key=lambda j: j.priority, reverse=True)

            # Count completed jobs today
            # This would require looking at items marked complete today - skip for now
            jobs_completed_today = 0

            # Calculate weekly stats
            emp_completed_items = completed_items_by_tech.get(emp_id, [])
            week_stats = _calculate_weekly_stats(emp_id, emp_punches, emp_completed_items, emp_items, today, invoice_date_by_sls_id)

            # Calculate weekly job progress
            all_items_for_tech = emp_items + emp_completed_items
            week_jobs, job_metrics = _calculate_weekly_job_progress(
                emp_id,
                emp_punches,
                all_items_for_tech,
                headers_cache,
                operations_cache,
                self._gateway,
                invoice_date_by_sls_id,
                today
            )

            # Calculate trend metrics
            trend_metrics = _calculate_trend_metrics(week_stats, week_jobs, today)

            # Calculate efficiency % from WEEKLY hours (total billed / total clocked for the week)
            week_total_clocked = sum(day.hours_clocked for day in week_stats)
            week_total_billed = sum(day.hours_billed for day in week_stats)
            efficiency_pct = (week_total_billed / week_total_clocked * 100) if week_total_clocked > 0 else 0.0

            # Get efficiency streak
            efficiency_streak = self._config.get_tech_streak(emp_id)

            # At target today? (based on today's efficiency)
            at_target = efficiency_pct >= targets.tech_efficiency_target_pct

            if at_target:
                techs_at_target_count += 1

            # Determine status message
            if current_job:
                status = f"Working on {current_job.sls_id}"
            elif current_punch:
                status = "Clocked In"
            else:
                status = "Clocked Out"

            tech_stats = TechnicianDailyStats(
                emp_id=emp_id,
                emp_name=emp_name,
                branch_id=branch_id or "",
                hours_billable_today=round(hours_billable, 2),
                hours_target_today=targets.tech_daily_hours_target,
                hours_completion_pct=round((hours_billable / targets.tech_daily_hours_target * 100) if targets.tech_daily_hours_target > 0 else 0.0, 1),
                jobs_completed_today=jobs_completed_today,
                hours_clocked_today=round(hours_clocked, 2),
                efficiency_pct=round(efficiency_pct, 1),
                is_clocked_in=current_punch is not None,
                current_job=current_job,
                status=status,
                queued_jobs=queued_jobs[:10],  # Limit to top 10
                queued_jobs_count=len(queued_jobs),
                queued_hours_estimate=round(queued_hours, 1),
                efficiency_streak_days=efficiency_streak,
                at_target_today=at_target,
                week_stats=week_stats,
                week_jobs=week_jobs,
                jobs_completed_this_week=job_metrics['jobs_completed_this_week'],
                avg_job_completion_pct=job_metrics['avg_job_completion_pct'],
                speed_rating=job_metrics['speed_rating'],
                # Trend metrics
                avg_efficiency_last_7_days=trend_metrics['avg_efficiency_last_7_days'],
                best_day_efficiency=trend_metrics['best_day_efficiency'],
                best_day_date=trend_metrics['best_day_date'],
                efficiency_trend=0.0,  # Would need 14 days of data to calculate week-over-week
                hours_billed_trend=0.0,  # Would need 14 days of data to calculate week-over-week
                jobs_completed_trend=0.0,  # Would need 14 days of data to calculate week-over-week
                # Power metrics
                total_hours_billed_this_week=trend_metrics['total_hours_billed_this_week'],
                total_hours_clocked_this_week=trend_metrics['total_hours_clocked_this_week'],
                days_worked_this_week=trend_metrics['days_worked_this_week'],
                avg_daily_efficiency=trend_metrics['avg_daily_efficiency'],
                consistency_score=trend_metrics['consistency_score'],
                improvement_rate=trend_metrics['improvement_rate'],
                jobs_in_progress=trend_metrics['jobs_in_progress'],
                avg_job_time=trend_metrics['avg_job_time'],
                fastest_job_time=trend_metrics['fastest_job_time'],
                comeback_rate=0.0,  # Would need rework tracking to calculate
            )

            technicians.append(tech_stats)
            total_efficiency += efficiency_pct

        # Calculate average efficiency
        avg_efficiency = (total_efficiency / len(technicians)) if technicians else 0.0

        # Pagination: Sort by efficiency descending, then paginate
        technicians.sort(key=lambda t: t.efficiency_pct, reverse=True)

        total_techs = len(technicians)

        # Paginate first
        total_pages = (total_techs + page_size - 1) // page_size if total_techs > 0 else 1
        start_idx = (page - 1) * page_size
        end_idx = start_idx + page_size
        paginated_techs = technicians[start_idx:end_idx]
        has_more = end_idx < total_techs

        # Determine jobs limit based on VISIBLE tech count on this page (dynamic layout)
        # 1-4 techs visible: 1 row, 20 jobs TOTAL (10 per column)
        # 5-8 techs visible: 2 rows, 10 jobs TOTAL (5 per column)
        # 9-12 techs visible: 3 rows, 6 jobs TOTAL (3 per column)
        visible_techs = len(paginated_techs)
        if visible_techs <= 4:
            jobs_limit = 20
        elif visible_techs <= 8:
            jobs_limit = 10
        else:
            jobs_limit = 4

        # Apply jobs limit to only the visible technicians on this page
        for tech in paginated_techs:
            tech.week_jobs = tech.week_jobs[:jobs_limit]

        return TechnicianGridView(
            branch_id=branch_id,
            as_of=now,
            technicians=paginated_techs,
            total_techs=total_techs,
            techs_at_target=techs_at_target_count,
            avg_efficiency=round(avg_efficiency, 1),
            page=page,
            page_size=page_size,
            total_pages=total_pages,
            has_more=has_more,
        )

    # ================================================================
    # SERVICE WRITER METRICS
    # ================================================================

    def get_service_writer_metrics(self, branch_id: Optional[str] = None, emp_id: Optional[str] = None) -> ServiceWriterMetrics:
        """Get metrics for a specific service writer"""
        now = datetime.now(timezone.utc)
        today = date.today()
        thirty_days_ago = today - timedelta(days=30)

        targets = self._config.get_branch_targets(branch_id or "DEFAULT")

        # Quotes created today (use proper date format with quotes)
        where_quotes_today = f'Estimate eq 1 and DateCreate >= "{today.isoformat()}"'
        if branch_id:
            where_quotes_today += f' and BrnId eq "{branch_id}"'
        if emp_id:
            where_quotes_today += f' and EmpIdWriter eq "{emp_id}"'

        quotes_today = self._gateway.search_service_order_headers(where=where_quotes_today, limit=200)
        quotes_created_today = len(quotes_today)

        # Quotes approved today (converted from estimate to work order)
        # This is tricky - when they convert estimate, it creates a NEW record
        # So we need to look at non-estimate work orders created today
        where_approved_today = f'Estimate eq 0 and DateCreate >= "{today.isoformat()}"'
        if branch_id:
            where_approved_today += f' and BrnId eq "{branch_id}"'
        if emp_id:
            where_approved_today += f' and EmpIdWriter eq "{emp_id}"'

        approved_today = self._gateway.search_service_order_headers(where=where_approved_today, limit=200)
        quotes_approved_today = len(approved_today)

        # Pending quotes (estimates still open)
        where_pending = "Estimate eq 1 and Posted eq 0"
        if branch_id:
            where_pending += f' and BrnId eq "{branch_id}"'
        if emp_id:
            where_pending += f' and EmpIdWriter eq "{emp_id}"'

        pending_quotes = self._gateway.search_service_order_headers(where=where_pending, limit=500)
        quotes_pending = len(pending_quotes)

        # Conversion rate (last 30 days) - use proper date format with quotes
        where_quotes_30d = f'Estimate eq 1 and DateCreate >= "{thirty_days_ago.isoformat()}"'
        if branch_id:
            where_quotes_30d += f' and BrnId eq "{branch_id}"'
        if emp_id:
            where_quotes_30d += f' and EmpIdWriter eq "{emp_id}"'

        quotes_30d = self._gateway.search_service_order_headers(where=where_quotes_30d, limit=1000)

        where_approved_30d = f'Estimate eq 0 and DateCreate >= "{thirty_days_ago.isoformat()}"'
        if branch_id:
            where_approved_30d += f' and BrnId eq "{branch_id}"'
        if emp_id:
            where_approved_30d += f' and EmpIdWriter eq "{emp_id}"'

        approved_30d = self._gateway.search_service_order_headers(where=where_approved_30d, limit=1000)

        quote_approval_rate = (len(approved_30d) / len(quotes_30d) * 100) if len(quotes_30d) > 0 else 0.0

        # Waiting on customer (open, non-estimate, waiting field = true)
        where_waiting = "Posted eq 0 and Estimate eq 0 and Wait eq 1"
        if branch_id:
            where_waiting += f' and BrnId eq "{branch_id}"'
        if emp_id:
            where_waiting += f' and EmpIdWriter eq "{emp_id}"'

        waiting_jobs = self._gateway.search_service_order_headers(where=where_waiting, limit=500)
        jobs_waiting_customer = len(waiting_jobs)

        # Average wait age and jobs over 24h
        total_wait_hours = 0.0
        jobs_over_24h = 0
        for job in waiting_jobs:
            if job.date_update:
                age_hours = (now - job.date_update).total_seconds() / 3600
                total_wait_hours += age_hours
                if age_hours > 24:
                    jobs_over_24h += 1

        avg_wait_age = (total_wait_hours / jobs_waiting_customer) if jobs_waiting_customer > 0 else 0.0

        # On-time promise (jobs delivered today with promise dates)
        # Use proper date range format per API documentation
        tomorrow = today + timedelta(days=1)
        where_delivered = f'DateInvoice >= "{today.isoformat()}" and DateInvoice < "{tomorrow.isoformat()}" and Estimate eq 0'
        if branch_id:
            where_delivered += f' and BrnId eq "{branch_id}"'
        if emp_id:
            where_delivered += f' and EmpIdWriter eq "{emp_id}"'

        delivered_today = self._gateway.search_service_order_headers(where=where_delivered, limit=200)

        jobs_on_time = 0
        jobs_with_promise = 0
        for job in delivered_today:
            if job.date_promise and job.date_invoice:
                jobs_with_promise += 1
                if job.date_invoice.date() <= job.date_promise.date():
                    jobs_on_time += 1

        on_time_pct = (jobs_on_time / jobs_with_promise * 100) if jobs_with_promise > 0 else 0.0

        emp_name = self._gateway.get_employee_name(emp_id) if emp_id else None

        return ServiceWriterMetrics(
            branch_id=branch_id,
            emp_id=emp_id,
            emp_name=emp_name,
            as_of=now,
            quotes_created_today=quotes_created_today,
            quotes_approved_today=quotes_approved_today,
            quotes_pending=quotes_pending,
            quote_approval_rate_pct=round(quote_approval_rate, 1),
            target_approval_rate_pct=targets.quote_conversion_target_pct,
            avg_approval_time_hours=round(avg_wait_age, 1),
            target_approval_time_hours=targets.avg_approval_time_target_hours,
            jobs_waiting_customer=jobs_waiting_customer,
            avg_wait_age_hours=round(avg_wait_age, 1),
            jobs_waiting_over_24h=jobs_over_24h,
            jobs_delivered_today=len(delivered_today),
            jobs_on_time_today=jobs_on_time,
            on_time_promise_pct=round(on_time_pct, 1),
            target_on_time_pct=targets.on_time_delivery_target_pct,
        )

    def get_service_writers_summary(self, branch_id: Optional[str] = None) -> ServiceWritersSummary:
        """Get summary of all service writers"""
        now = datetime.now(timezone.utc)
        today = date.today()

        # Instead of iterating through all employees, find service writers by looking at who created work orders recently
        # Get orders created in last 30 days using proper date format
        thirty_days_ago = today - timedelta(days=30)
        where_recent = f'DateCreate >= "{thirty_days_ago.isoformat()}" and Estimate eq 0'
        if branch_id:
            where_recent += f' and BrnId eq "{branch_id}"'

        recent_orders = self._gateway.search_service_order_headers(where=where_recent, limit=2000)

        # Collect unique writer IDs
        writer_ids = set()
        for order in recent_orders:
            emp_id = _get_attr(order, 'emp_id_writer')
            if emp_id:
                writer_ids.add(emp_id)

        # Get metrics for each active writer
        writers = []
        total_quotes = 0
        total_approved = 0

        for emp_id in writer_ids:
            try:
                writer_metrics = self.get_service_writer_metrics(branch_id, emp_id)
                writers.append(writer_metrics)
                total_quotes += writer_metrics.quotes_created_today
                total_approved += writer_metrics.quotes_approved_today
            except Exception as e:
                logger.warning(f"Failed to get metrics for writer {emp_id}: {e}")
                continue

        shop_approval_rate = sum(w.quote_approval_rate_pct for w in writers) / len(writers) if writers else 0.0
        shop_on_time_rate = sum(w.on_time_promise_pct for w in writers) / len(writers) if writers else 0.0

        return ServiceWritersSummary(
            branch_id=branch_id,
            as_of=now,
            writers=writers,
            total_quotes_today=total_quotes,
            total_approved_today=total_approved,
            shop_approval_rate=round(shop_approval_rate, 1),
            shop_on_time_rate=round(shop_on_time_rate, 1),
        )

    # ================================================================
    # QUALITY METRICS
    # ================================================================

    def get_quality_metrics(self, branch_id: Optional[str] = None) -> QualityMetrics:
        """Get quality and safety metrics"""
        now = datetime.now(timezone.utc)
        today = date.today()
        thirty_days_ago = today - timedelta(days=30)

        # Get safety metrics from config
        safety = self._config.update_safety_streaks(branch_id)

        # Comeback rate (last 30 days)
        # Use proper date range format per API documentation
        where_completed_30d = f'DateInvoice >= "{thirty_days_ago.isoformat()}" and Estimate eq 0'
        if branch_id:
            where_completed_30d += f' and BrnId eq "{branch_id}"'

        completed_30d = self._gateway.search_service_order_headers(where=where_completed_30d, limit=3000)

        comebacks_30d = sum(1 for job in completed_30d if _get_attr(job, 'comeback', 0))
        jobs_completed_30d = len(completed_30d)

        comeback_rate = (comebacks_30d / jobs_completed_30d * 100) if jobs_completed_30d > 0 else 0.0

        # First-time-fix rate = 100% - comeback rate
        first_time_fix_rate = 100.0 - comeback_rate

        return QualityMetrics(
            branch_id=branch_id,
            as_of=now,
            jobs_completed_30d=jobs_completed_30d,
            comebacks_30d=comebacks_30d,
            comeback_rate_pct=round(comeback_rate, 1),
            first_time_fix_rate_pct=round(first_time_fix_rate, 1),
            days_since_last_incident=safety.days_since_last_incident,
            last_incident_date=safety.last_incident_date,
            safety_milestone_30=safety.safety_milestone_30,
            safety_milestone_60=safety.safety_milestone_60,
            safety_milestone_90=safety.safety_milestone_90,
            comeback_free_days=safety.comeback_free_days,
            last_comeback_date=safety.last_comeback_date,
        )

    # ================================================================
    # FLOW & BLOCKERS
    # ================================================================

    def get_flow_metrics(self, branch_id: Optional[str] = None) -> FlowMetrics:
        """Get job flow and blocker metrics"""
        now = datetime.now(timezone.utc)

        # Get all open jobs
        where_open = "Posted eq 0 and Estimate eq 0"
        if branch_id:
            where_open += f' and BrnId eq "{branch_id}"'

        open_headers = self._gateway.search_service_order_headers(where=where_open, limit=1000, fetch_all=True)

        # Get all items for these jobs
        sls_ids = [h.id for h in open_headers]
        if not sls_ids:
            return FlowMetrics(branch_id=branch_id, as_of=now)

        # Build WHERE for items
        sls_conditions = " or ".join([f'SlsId eq "{sls_id}"' for sls_id in sls_ids[:100]])
        items_where = f"({sls_conditions})"

        items = self._gateway.search_service_order_items(where=items_where, limit=10000)

        # Group items by sls_id
        items_by_sls = defaultdict(list)
        for item in items:
            items_by_sls[item.sls_id].append(item)

        # Get punches for these items (to see if techs are actively working)
        item_ids = [item.id for item in items]
        active_punch_item_ids = set()
        if item_ids:
            item_id_conditions = " or ".join([f'ParentItmId eq {item_id}' for item_id in item_ids[:500]])
            punches_where = f"({item_id_conditions}) and DateEnd eq null"
            active_punches = self._gateway.search_employee_punches(where=punches_where, limit=2000)

            for punch in active_punches:
                parent_id = getattr(punch, 'parent_itm_id', None)
                if parent_id:
                    active_punch_item_ids.add(parent_id)

        # Categorize jobs
        jobs_in_progress = 0
        jobs_ready_to_repair = 0
        jobs_waiting_parts = 0
        jobs_waiting_customer = 0
        jobs_waiting_assignment = 0
        jobs_ready_pickup = 0

        blocked_jobs = []

        for header in open_headers:
            header_items = items_by_sls.get(header.id, [])

            # Check if any item is being worked on (has active punch)
            has_active_work = any(item.id in active_punch_item_ids for item in header_items)

            # Check for backordered parts
            has_backorder = any((_get_attr(item, 'qty_backorder', 0) or 0) > 0 for item in header_items)

            # Check if waiting on customer (wait field is integer, 0 = not waiting, 1 = waiting)
            waiting_customer = _get_attr(header, 'wait', 0) == 1

            # Check if all items are complete
            all_complete = all(_get_attr(item, 'complete', 0) for item in header_items) if header_items else False

            # Check if has tech assigned
            has_tech_assigned = any(_get_attr(item, 'emp_id_lbr') for item in header_items)

            # Categorize
            if all_complete:
                jobs_ready_pickup += 1
            elif has_active_work:
                jobs_in_progress += 1
            elif waiting_customer:
                jobs_waiting_customer += 1

                # Add to blocked jobs
                blocked_hours = sum(float(_get_attr(item, 'hrs_flat', 0)) for item in header_items if not _get_attr(item, 'complete', 0))
                date_update = _get_attr(header, 'date_update')
                blocked_jobs.append(JobBlocker(
                    sls_id=_get_attr(header, 'id', ''),
                    customer_name=_get_attr(header, 'cus_name'),
                    vehicle_info=_get_attr(header, 'unt_id'),
                    blocked_reason="Waiting on Customer",
                    blocked_since=date_update,
                    blocked_hours=(now - date_update).total_seconds() / 3600 if date_update else 0.0,
                    estimated_hours=blocked_hours,
                    blocked_by="Customer",
                ))
            elif has_backorder:
                jobs_waiting_parts += 1

                # Add to blocked jobs
                blocked_hours = sum(float(_get_attr(item, 'hrs_flat', 0)) for item in header_items if not _get_attr(item, 'complete', 0))
                date_update = _get_attr(header, 'date_update')
                blocked_jobs.append(JobBlocker(
                    sls_id=_get_attr(header, 'id', ''),
                    customer_name=_get_attr(header, 'cus_name'),
                    vehicle_info=_get_attr(header, 'unt_id'),
                    blocked_reason="Waiting on Parts",
                    blocked_since=date_update,
                    blocked_hours=(now - date_update).total_seconds() / 3600 if date_update else 0.0,
                    estimated_hours=blocked_hours,
                    blocked_by="Parts Department",
                ))
            elif not has_tech_assigned:
                jobs_waiting_assignment += 1
            else:
                jobs_ready_to_repair += 1

        total_blocked_hours = sum(job.estimated_hours for job in blocked_jobs)

        # Count parts ordered vs not ordered (would need purchase order data - skip for now)
        jobs_parts_not_ordered = 0
        jobs_parts_ordered = jobs_waiting_parts

        return FlowMetrics(
            branch_id=branch_id,
            as_of=now,
            jobs_in_progress=jobs_in_progress,
            jobs_ready_to_repair=jobs_ready_to_repair,
            jobs_waiting_parts=jobs_waiting_parts,
            jobs_waiting_customer=jobs_waiting_customer,
            jobs_waiting_assignment=jobs_waiting_assignment,
            jobs_ready_pickup=jobs_ready_pickup,
            blocked_jobs=blocked_jobs,
            total_blocked_hours=round(total_blocked_hours, 1),
            jobs_parts_not_ordered=jobs_parts_not_ordered,
            jobs_parts_ordered=jobs_parts_ordered,
        )

    # ================================================================
    # GAMIFICATION / MOTIVATION
    # ================================================================

    def get_daily_mission(self, branch_id: Optional[str] = None) -> DailyMission:
        """Get today's daily mission/goal"""
        today = date.today()
        targets = self._config.get_branch_targets(branch_id or "DEFAULT")

        # Get current performance
        perf = self.get_shop_performance(branch_id)

        # Calculate overall progress (average of goals)
        vehicle_progress = (perf.vehicles_completed_today / targets.daily_vehicles_target * 100) if targets.daily_vehicles_target > 0 else 0.0
        hours_progress = (perf.billable_hours_today / targets.daily_hours_target * 100) if targets.daily_hours_target > 0 else 0.0
        on_time_progress = (perf.on_time_delivery_pct / targets.on_time_delivery_target_pct * 100) if targets.on_time_delivery_target_pct > 0 else 0.0

        overall_progress = (vehicle_progress + hours_progress + on_time_progress) / 3.0

        return DailyMission(
            mission_date=today,
            branch_id=branch_id,
            mission_title=f"Today's Mission: Complete {targets.daily_vehicles_target} Vehicles",
            mission_description=f"Finish {targets.daily_vehicles_target} vehicles, {targets.daily_hours_target:.0f} hours, and reach {targets.on_time_delivery_target_pct:.0f}% on-time delivery",
            goal_vehicles=targets.daily_vehicles_target,
            actual_vehicles=perf.vehicles_completed_today,
            goal_on_time_pct=targets.on_time_delivery_target_pct,
            actual_on_time_pct=perf.on_time_delivery_pct,
            goal_hours=targets.daily_hours_target,
            actual_hours=perf.billable_hours_today,
            overall_progress_pct=round(min(overall_progress, 100.0), 1),
            is_completed=overall_progress >= 100.0,
        )

    def get_team_streaks(self, branch_id: Optional[str] = None) -> TeamStreaks:
        """Get team-wide streaks and achievements"""
        now = datetime.now(timezone.utc)

        # Get tech stats
        tech_grid = self.get_technician_grid(branch_id)

        # Get safety metrics
        safety = self._config.update_safety_streaks(branch_id)

        # Calculate team efficiency
        team_efficiency = tech_grid.avg_efficiency

        return TeamStreaks(
            branch_id=branch_id,
            as_of=now,
            techs_at_target=tech_grid.techs_at_target,
            total_active_techs=tech_grid.total_techs,
            team_efficiency_pct=team_efficiency,
            comeback_free_days=safety.comeback_free_days,
            safety_incident_free_days=safety.days_since_last_incident,
            comeback_milestone_30=safety.comeback_free_days >= 30,
            comeback_milestone_60=safety.comeback_free_days >= 60,
            comeback_milestone_90=safety.comeback_free_days >= 90,
            safety_milestone_30=safety.safety_milestone_30,
            safety_milestone_60=safety.safety_milestone_60,
            safety_milestone_90=safety.safety_milestone_90,
        )

    # ================================================================
    # COMBINED DASHBOARDS
    # ================================================================

    def get_shop_floor_dashboard(self, branch_id: Optional[str] = None) -> ShopFloorDashboard:
        """Get complete shop floor dashboard"""
        now = datetime.now(timezone.utc)

        shop_perf = self.get_shop_performance(branch_id)
        tech_grid = self.get_technician_grid(branch_id)
        mission = self.get_daily_mission(branch_id)
        streaks = self.get_team_streaks(branch_id)

        # Most improved (simplified - would need historical data)
        most_improved = None

        return ShopFloorDashboard(
            branch_id=branch_id,
            as_of=now,
            shop_performance=shop_perf,
            technician_grid=tech_grid,
            daily_mission=mission,
            team_streaks=streaks,
            most_improved=most_improved,
        )

    def get_service_desk_dashboard(self, branch_id: Optional[str] = None) -> ServiceDeskDashboard:
        """Get service desk dashboard"""
        now = datetime.now(timezone.utc)

        writer_metrics = self.get_service_writers_summary(branch_id)
        quality = self.get_quality_metrics(branch_id)
        flow = self.get_flow_metrics(branch_id)
        shop_perf = self.get_shop_performance(branch_id)

        return ServiceDeskDashboard(
            branch_id=branch_id,
            as_of=now,
            writer_metrics=writer_metrics,
            quality_metrics=quality,
            flow_metrics=flow,
            shop_performance=shop_perf,
        )

    def get_management_dashboard(self, branch_id: Optional[str] = None) -> ManagementDashboard:
        """Get management/executive dashboard"""
        now = datetime.now(timezone.utc)

        shop_perf = self.get_shop_performance(branch_id)
        quality = self.get_quality_metrics(branch_id)
        streaks = self.get_team_streaks(branch_id)
        flow = self.get_flow_metrics(branch_id)
        writers = self.get_service_writers_summary(branch_id)

        return ManagementDashboard(
            branch_id=branch_id,
            as_of=now,
            shop_performance=shop_perf,
            quality_metrics=quality,
            team_streaks=streaks,
            flow_metrics=flow,
            writer_summary=writers,
        )
