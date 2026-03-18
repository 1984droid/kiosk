"""
Celery Configuration for Background Tasks
Async processing, scheduled jobs, and long-running operations
"""

import os
from celery import Celery
from celery.schedules import crontab

# Set default Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# Create Celery app
app = Celery('excede_backend')

# Load config from Django settings with CELERY_ prefix
app.config_from_object('django.conf:settings', namespace='CELERY')

# Auto-discover tasks from all installed apps
app.autodiscover_tasks()


# ============================================================================
# CELERY BEAT SCHEDULE (Periodic Tasks)
# ============================================================================

app.conf.beat_schedule = {
    # Sync data from Excede API every hour
    'sync-excede-data-hourly': {
        'task': 'core.tasks.sync_all_excede_data',
        'schedule': crontab(minute=0),  # Every hour at :00
    },

    # Retry failed webhooks every 5 minutes
    'retry-failed-webhooks': {
        'task': 'core.tasks.retry_pending_webhooks',
        'schedule': crontab(minute='*/5'),  # Every 5 minutes
    },

    # Generate daily reports at 6 AM
    'generate-daily-reports': {
        'task': 'core.tasks.generate_daily_reports',
        'schedule': crontab(hour=6, minute=0),  # 6:00 AM daily
    },

    # Clean up old logs weekly
    'cleanup-old-logs': {
        'task': 'core.tasks.cleanup_old_logs',
        'schedule': crontab(day_of_week=0, hour=2, minute=0),  # Sunday 2:00 AM
    },

    # Update cache statistics hourly
    'update-cache-stats': {
        'task': 'core.tasks.update_cache_statistics',
        'schedule': crontab(minute=30),  # Every hour at :30
    },

    # Archive old webhook deliveries monthly
    'archive-webhook-deliveries': {
        'task': 'core.tasks.archive_old_webhook_deliveries',
        'schedule': crontab(day_of_month=1, hour=3, minute=0),  # 1st of month 3:00 AM
    },
}


# ============================================================================
# CELERY CONFIGURATION
# ============================================================================

app.conf.update(
    # Result backend
    result_expires=3600,  # Results expire after 1 hour

    # Task settings
    task_serializer='json',
    result_serializer='json',
    accept_content=['json'],
    timezone='UTC',
    enable_utc=True,

    # Task execution
    task_track_started=True,
    task_time_limit=3600,  # 1 hour hard limit
    task_soft_time_limit=3000,  # 50 minutes soft limit

    # Worker settings
    worker_prefetch_multiplier=4,
    worker_max_tasks_per_child=1000,

    # Task routing
    task_routes={
        'core.tasks.sync_*': {'queue': 'sync'},
        'core.tasks.generate_*': {'queue': 'reports'},
        'core.tasks.send_*': {'queue': 'notifications'},
        'core.tasks.deliver_*': {'queue': 'webhooks'},
    },

    # Result backend settings
    result_backend_transport_options={
        'master_name': 'mymaster',
        'visibility_timeout': 3600,
    },
)


@app.task(bind=True)
def debug_task(self):
    """Debug task for testing Celery"""
    print(f'Request: {self.request!r}')
