"""
Celery Background Tasks
Async operations, scheduled jobs, and long-running processes
"""

import logging
from datetime import datetime, timedelta
from django.utils import timezone
from django.db import transaction
from django.core.cache import cache
from celery import shared_task, group, chain
from celery.exceptions import SoftTimeLimitExceeded

from core.models import (
    Branch, Employee, Customer, ServiceOrder, PartsOrder,
    EmployeePunch, APIKeyUsageLog
)

logger = logging.getLogger('core.tasks')


# ============================================================================
# DATA SYNC TASKS
# ============================================================================

@shared_task(bind=True, max_retries=3, default_retry_delay=300)
def sync_all_excede_data(self):
    """
    Sync all data from Excede API
    Scheduled task that runs hourly
    """
    try:
        from core.management.commands.sync_excede_data import Command

        logger.info("Starting scheduled Excede data sync")
        start_time = timezone.now()

        # Run sync command
        cmd = Command()
        result = cmd.handle(
            tables='branches,employees,customers,service_orders,parts_orders',
            days=7,  # Sync last 7 days
        )

        duration = (timezone.now() - start_time).total_seconds()
        logger.info(f"Excede data sync completed in {duration:.2f}s")

        return {
            'status': 'success',
            'duration_seconds': duration,
            'timestamp': timezone.now().isoformat(),
        }

    except SoftTimeLimitExceeded:
        logger.error("Excede data sync timed out")
        raise self.retry(countdown=600)  # Retry in 10 minutes

    except Exception as e:
        logger.error(f"Excede data sync failed: {str(e)}")
        raise self.retry(exc=e)


@shared_task
def sync_single_table(table_name, days=7):
    """
    Sync a single table from Excede API
    Can be called directly or as part of parallel sync
    """
    from core.management.commands.sync_excede_data import Command

    logger.info(f"Syncing table: {table_name}")
    cmd = Command()

    try:
        result = cmd.handle(tables=table_name, days=days)
        return {
            'table': table_name,
            'status': 'success',
            'records': result.get('total_records', 0),
        }
    except Exception as e:
        logger.error(f"Failed to sync {table_name}: {str(e)}")
        return {
            'table': table_name,
            'status': 'error',
            'error': str(e),
        }


@shared_task
def sync_tables_parallel(tables=None, days=7):
    """
    Sync multiple tables in parallel using Celery groups
    Much faster than sequential sync
    """
    if not tables:
        tables = ['branches', 'employees', 'customers', 'service_orders', 'parts_orders']

    logger.info(f"Starting parallel sync for {len(tables)} tables")

    # Create group of parallel tasks
    job = group(sync_single_table.s(table, days) for table in tables)
    result = job.apply_async()

    return {
        'status': 'started',
        'tables': tables,
        'group_id': result.id,
    }


# ============================================================================
# WEBHOOK TASKS
# ============================================================================

@shared_task(bind=True, max_retries=3)
def deliver_webhook_async(self, webhook_id, event_type, event_data):
    """
    Deliver webhook asynchronously
    Decouples webhook delivery from main request flow
    """
    from core.webhooks import WebhookDeliveryService
    from core.models import Webhook

    try:
        webhook = Webhook.objects.get(id=webhook_id)
        WebhookDeliveryService.deliver_webhook(webhook, event_type, event_data)

        return {
            'status': 'delivered',
            'webhook_id': webhook_id,
            'event_type': event_type,
        }

    except Webhook.DoesNotExist:
        logger.error(f"Webhook {webhook_id} not found")
        return {'status': 'error', 'error': 'Webhook not found'}

    except Exception as e:
        logger.error(f"Webhook delivery failed: {str(e)}")
        raise self.retry(exc=e, countdown=60)


@shared_task
def retry_pending_webhooks():
    """
    Retry all pending webhook deliveries
    Scheduled task that runs every 5 minutes
    """
    from core.webhooks import WebhookDeliveryService

    logger.info("Checking for pending webhook deliveries")
    retry_count = WebhookDeliveryService.retry_pending_deliveries()

    return {
        'status': 'completed',
        'retried_count': retry_count,
        'timestamp': timezone.now().isoformat(),
    }


@shared_task
def archive_old_webhook_deliveries(days=90):
    """
    Archive webhook deliveries older than specified days
    Keeps database size manageable
    """
    from core.webhooks import WebhookDelivery

    cutoff_date = timezone.now() - timedelta(days=days)

    # Count deliveries to archive
    old_deliveries = WebhookDelivery.objects.filter(created_at__lt=cutoff_date)
    count = old_deliveries.count()

    # Delete old deliveries (or move to archive table in production)
    deleted = old_deliveries.delete()

    logger.info(f"Archived {count} webhook deliveries older than {days} days")

    return {
        'status': 'completed',
        'archived_count': count,
        'cutoff_date': cutoff_date.isoformat(),
    }


# ============================================================================
# REPORT GENERATION TASKS
# ============================================================================

@shared_task(bind=True)
def generate_daily_reports(self):
    """
    Generate daily summary reports
    Scheduled task that runs at 6 AM daily
    """
    logger.info("Generating daily reports")

    yesterday = timezone.now() - timedelta(days=1)
    report_date = yesterday.date()

    # Generate branch reports in parallel
    branches = Branch.objects.filter(active=True)
    job = group(
        generate_branch_daily_report.s(branch.brn_id, str(report_date))
        for branch in branches
    )

    result = job.apply_async()

    return {
        'status': 'started',
        'report_date': str(report_date),
        'branches': branches.count(),
        'group_id': result.id,
    }


@shared_task
def generate_branch_daily_report(brn_id, report_date):
    """
    Generate daily report for a single branch
    """
    from core.reporting import parse_date_range

    logger.info(f"Generating daily report for branch {brn_id}")

    date_obj = datetime.fromisoformat(report_date)
    start_date = timezone.make_aware(datetime.combine(date_obj, datetime.min.time()))
    end_date = start_date + timedelta(days=1)

    # Calculate daily metrics
    service_orders = ServiceOrder.objects.filter(
        brn_id=brn_id,
        date_invoice__gte=start_date,
        date_invoice__lt=end_date
    )

    metrics = service_orders.aggregate(
        total_orders=Count('id'),
        total_revenue=Sum('amt_total'),
        total_labor=Sum('amt_labor'),
        total_parts=Sum('amt_parts'),
    )

    # Store report in cache or database
    report_key = f"daily_report:{brn_id}:{report_date}"
    cache.set(report_key, metrics, timeout=86400 * 30)  # Store for 30 days

    logger.info(f"Daily report generated for {brn_id}: {metrics['total_orders']} orders")

    return {
        'brn_id': brn_id,
        'report_date': report_date,
        'metrics': metrics,
    }


@shared_task(bind=True)
def generate_monthly_report(self, year, month, brn_id=None):
    """
    Generate comprehensive monthly report
    Long-running task with progress tracking
    """
    from django.db.models import Sum, Count, Avg

    logger.info(f"Generating monthly report for {year}-{month:02d}")

    # Update task state
    self.update_state(state='PROGRESS', meta={'current': 0, 'total': 100})

    # Date range
    start_date = timezone.make_aware(datetime(year, month, 1))
    if month == 12:
        end_date = timezone.make_aware(datetime(year + 1, 1, 1))
    else:
        end_date = timezone.make_aware(datetime(year, month + 1, 1))

    # Service orders
    self.update_state(state='PROGRESS', meta={'current': 25, 'total': 100, 'step': 'Service Orders'})
    so_qs = ServiceOrder.objects.filter(date_invoice__gte=start_date, date_invoice__lt=end_date)
    if brn_id:
        so_qs = so_qs.filter(brn_id=brn_id)

    service_metrics = so_qs.aggregate(
        total_orders=Count('id'),
        total_revenue=Sum('amt_total'),
        total_labor=Sum('amt_labor'),
        total_parts=Sum('amt_parts'),
        avg_order_value=Avg('amt_total'),
    )

    # Parts orders
    self.update_state(state='PROGRESS', meta={'current': 50, 'total': 100, 'step': 'Parts Orders'})
    po_qs = PartsOrder.objects.filter(date_invoice__gte=start_date, date_invoice__lt=end_date)
    if brn_id:
        po_qs = po_qs.filter(brn_id=brn_id)

    parts_metrics = po_qs.aggregate(
        total_orders=Count('id'),
        total_revenue=Sum('amt_total'),
    )

    # Employee hours
    self.update_state(state='PROGRESS', meta={'current': 75, 'total': 100, 'step': 'Employee Hours'})
    punches = EmployeePunch.objects.filter(
        date_start__gte=start_date,
        date_start__lt=end_date,
        date_end__isnull=False
    )

    total_hours = punches.aggregate(total=Sum('mins_elapsed'))['total'] or 0
    total_hours = total_hours / 60.0  # Convert to hours

    # Compile report
    self.update_state(state='PROGRESS', meta={'current': 100, 'total': 100, 'step': 'Finalizing'})

    report = {
        'period': {
            'year': year,
            'month': month,
            'start_date': start_date.isoformat(),
            'end_date': end_date.isoformat(),
        },
        'service_orders': service_metrics,
        'parts_orders': parts_metrics,
        'employee_hours': total_hours,
        'generated_at': timezone.now().isoformat(),
    }

    # Store report
    report_key = f"monthly_report:{year}:{month:02d}:{brn_id or 'all'}"
    cache.set(report_key, report, timeout=86400 * 90)  # Store for 90 days

    return report


# ============================================================================
# BATCH OPERATIONS
# ============================================================================

@shared_task(bind=True)
def batch_update_employees(self, employee_ids, update_data):
    """
    Update multiple employees in batch
    Progress tracking for long operations
    """
    total = len(employee_ids)
    updated = 0

    for i, emp_id in enumerate(employee_ids):
        try:
            employee = Employee.objects.get(emp_id=emp_id)

            for field, value in update_data.items():
                setattr(employee, field, value)

            employee.save()
            updated += 1

            # Update progress every 10 records
            if i % 10 == 0:
                self.update_state(
                    state='PROGRESS',
                    meta={'current': i + 1, 'total': total}
                )

        except Employee.DoesNotExist:
            logger.warning(f"Employee {emp_id} not found")

    return {
        'status': 'completed',
        'total': total,
        'updated': updated,
        'failed': total - updated,
    }


@shared_task
def batch_export_data(model_name, filters=None, format='json'):
    """
    Export large datasets asynchronously
    Prevents timeout on large data exports
    """
    logger.info(f"Starting batch export for {model_name}")

    model_map = {
        'service_orders': ServiceOrder,
        'customers': Customer,
        'employees': Employee,
    }

    if model_name not in model_map:
        return {'error': 'Invalid model name'}

    model = model_map[model_name]
    queryset = model.objects.all()

    # Apply filters
    if filters:
        queryset = queryset.filter(**filters)

    # Export data
    if format == 'json':
        from django.core import serializers
        data = serializers.serialize('json', queryset)
    elif format == 'csv':
        # Implement CSV export
        data = "CSV export not yet implemented"
    else:
        return {'error': 'Invalid format'}

    # Store export file
    export_key = f"export:{model_name}:{timezone.now().timestamp()}"
    cache.set(export_key, data, timeout=3600)  # Available for 1 hour

    return {
        'status': 'completed',
        'export_key': export_key,
        'record_count': queryset.count(),
        'expires_in': 3600,
    }


# ============================================================================
# MAINTENANCE TASKS
# ============================================================================

@shared_task
def cleanup_old_logs(days=90):
    """
    Clean up old API usage logs
    Keeps database size manageable
    """
    cutoff_date = timezone.now() - timedelta(days=days)

    # Delete old API usage logs
    old_logs = APIKeyUsageLog.objects.filter(timestamp__lt=cutoff_date)
    count = old_logs.count()
    old_logs.delete()

    logger.info(f"Deleted {count} API usage logs older than {days} days")

    return {
        'status': 'completed',
        'deleted_count': count,
        'cutoff_date': cutoff_date.isoformat(),
    }


@shared_task
def update_cache_statistics():
    """
    Update cache hit/miss statistics
    Scheduled task for monitoring
    """
    from core.cache import CacheStats

    stats = CacheStats.get_stats()

    logger.info(f"Cache stats: {stats['hits']} hits, {stats['misses']} misses, "
                f"{stats['hit_rate']:.2%} hit rate")

    return {
        'status': 'completed',
        'stats': stats,
        'timestamp': timezone.now().isoformat(),
    }


@shared_task
def warm_cache_all():
    """
    Warm all caches
    Can be triggered manually or scheduled
    """
    from core.cache import CacheWarmer

    logger.info("Starting cache warming")

    results = CacheWarmer.warm_all()

    return {
        'status': 'completed',
        'results': results,
        'timestamp': timezone.now().isoformat(),
    }


# ============================================================================
# HELPER IMPORTS FOR AGGREGATE
# ============================================================================

from django.db.models import Sum, Count, Avg
