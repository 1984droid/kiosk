# Celery Background Tasks Setup

## Overview

The Excede Backend API uses Celery for asynchronous task processing, scheduled jobs, and long-running operations.

## Architecture

```
┌─────────────────┐
│  Django API     │
│  (Web Server)   │
└────────┬────────┘
         │
         │ Enqueues Tasks
         ▼
┌─────────────────┐
│  Redis Broker   │◄──── Task Queue
└────────┬────────┘
         │
         │ Distributes Tasks
         ▼
┌─────────────────────────────┐
│  Celery Workers             │
│  ┌───────┐ ┌───────┐       │
│  │Worker1│ │Worker2│  ...  │
│  └───────┘ └───────┘       │
└─────────────────────────────┘
         │
         │ Stores Results
         ▼
┌─────────────────┐
│  Redis Backend  │◄──── Results Storage
└─────────────────┘
```

## Installation

### 1. Install Celery and Dependencies

```bash
pip install celery==5.3.4
pip install redis==5.0.1
pip install celery[redis]
pip install flower  # Optional: web-based monitoring
```

### 2. Update requirements.txt

```txt
celery==5.3.4
redis==5.0.1
flower==2.0.1
```

### 3. Install Redis Server

**Windows:**
```bash
# Download from: https://github.com/microsoftarchive/redis/releases
# Or use WSL/Docker
docker run -d -p 6379:6379 redis:7-alpine
```

**Linux/Mac:**
```bash
# Ubuntu/Debian
sudo apt-get install redis-server

# macOS
brew install redis
```

## Configuration

### 1. Update Django Settings

Add to `config/settings.py`:

```python
# ============================================================================
# CELERY CONFIGURATION
# ============================================================================

# Celery broker (Redis)
CELERY_BROKER_URL = os.environ.get('CELERY_BROKER_URL', 'redis://localhost:6379/0')

# Result backend (Redis)
CELERY_RESULT_BACKEND = os.environ.get('CELERY_RESULT_BACKEND', 'redis://localhost:6379/1')

# Cache backend (Redis)
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': os.environ.get('REDIS_URL', 'redis://127.0.0.1:6379/2'),
        'OPTIONS': {
            'db': 2,
            'parser_class': 'redis.connection.PythonParser',
            'pool_class': 'redis.BlockingConnectionPool',
        }
    }
}
```

### 2. Update `__init__.py`

Create/update `config/__init__.py`:

```python
from .celery import app as celery_app

__all__ = ('celery_app',)
```

## Running Celery

### Development

```bash
# Terminal 1: Start Django
python manage.py runserver

# Terminal 2: Start Celery Worker
celery -A config worker --loglevel=info --pool=solo

# Terminal 3: Start Celery Beat (scheduler)
celery -A config beat --loglevel=info

# Terminal 4: Start Flower (monitoring UI)
celery -A config flower --port=5555
```

Access Flower at: http://localhost:5555

### Production

```bash
# Start worker as daemon
celery multi start worker1 -A config --pidfile=/var/run/celery/%n.pid --logfile=/var/log/celery/%n%I.log

# Start beat as daemon
celery -A config beat --detach --pidfile=/var/run/celery/beat.pid --logfile=/var/log/celery/beat.log

# Start flower as daemon
celery -A config flower --port=5555 --detach
```

## Task Queues

The system uses multiple queues for task prioritization:

| Queue | Purpose | Tasks |
|-------|---------|-------|
| `celery` | Default queue | General tasks |
| `sync` | Data synchronization | Excede API sync |
| `reports` | Report generation | Daily/monthly reports |
| `webhooks` | Webhook delivery | Event notifications |
| `notifications` | Email/SMS | Alerts and notifications |

## Scheduled Tasks

### Current Schedule

| Task | Schedule | Description |
|------|----------|-------------|
| `sync-excede-data-hourly` | Every hour | Sync all data from Excede |
| `retry-failed-webhooks` | Every 5 min | Retry pending webhooks |
| `generate-daily-reports` | 6:00 AM daily | Generate daily summaries |
| `cleanup-old-logs` | Sunday 2:00 AM | Clean old API logs |
| `update-cache-stats` | Every hour :30 | Update cache metrics |
| `archive-webhook-deliveries` | 1st of month 3:00 AM | Archive old deliveries |

## Task Management API

### Get Task Status

```bash
GET /api/v1/tasks/{task_id}/

Response:
{
  "task_id": "abc123...",
  "status": "SUCCESS",
  "result": {...}
}
```

### List Active Tasks

```bash
GET /api/v1/tasks/active/

Response:
{
  "active": {...},
  "scheduled": {...}
}
```

### Trigger Task Manually

```bash
POST /api/v1/tasks/trigger/
{
  "task": "core.tasks.sync_all_excede_data",
  "kwargs": {"days": 7}
}

Response:
{
  "task_id": "def456...",
  "status": "PENDING"
}
```

### Cancel Task

```bash
POST /api/v1/tasks/{task_id}/cancel/

Response:
{
  "task_id": "abc123...",
  "status": "REVOKED"
}
```

## Available Tasks

### Data Synchronization

```python
# Sync all data
from core.tasks import sync_all_excede_data
result = sync_all_excede_data.delay()

# Sync specific table
from core.tasks import sync_single_table
result = sync_single_table.delay('service_orders', days=30)

# Parallel sync
from core.tasks import sync_tables_parallel
result = sync_tables_parallel.delay(['branches', 'employees'])
```

### Report Generation

```python
# Daily reports
from core.tasks import generate_daily_reports
result = generate_daily_reports.delay()

# Monthly report
from core.tasks import generate_monthly_report
result = generate_monthly_report.delay(2026, 3, brn_id='120')
```

### Batch Operations

```python
# Batch update
from core.tasks import batch_update_employees
result = batch_update_employees.delay(
    ['EMP001', 'EMP002'],
    {'active': False}
)

# Batch export
from core.tasks import batch_export_data
result = batch_export_data.delay('service_orders', format='json')
```

### Webhooks

```python
# Async webhook delivery
from core.tasks import deliver_webhook_async
result = deliver_webhook_async.delay(
    webhook_id=1,
    event_type='service_order.created',
    event_data={...}
)

# Retry pending
from core.tasks import retry_pending_webhooks
result = retry_pending_webhooks.delay()
```

### Maintenance

```python
# Clean old logs
from core.tasks import cleanup_old_logs
result = cleanup_old_logs.delay(days=90)

# Warm cache
from core.tasks import warm_cache_all
result = warm_cache_all.delay()
```

## Monitoring

### Flower Dashboard

Access at http://localhost:5555

- View active/scheduled tasks
- Monitor worker status
- Inspect task results
- View task history
- Manage task queues

### Task Logs

```bash
# Worker logs
tail -f /var/log/celery/worker1.log

# Beat logs
tail -f /var/log/celery/beat.log
```

### Redis CLI

```bash
# Connect to Redis
redis-cli

# Check queue length
LLEN celery
LLEN sync
LLEN reports

# View keys
KEYS celery-task-meta-*
```

## Troubleshooting

### Worker Not Processing Tasks

```bash
# Check Redis connection
redis-cli ping

# Check worker status
celery -A config inspect active

# Restart worker
celery multi restart worker1 -A config
```

### Tasks Stuck in PENDING

```bash
# Check if workers are running
celery -A config inspect ping

# Check queue
redis-cli
> LLEN celery
```

### Memory Issues

```bash
# Set max tasks per worker
celery -A config worker --max-tasks-per-child=100

# Set memory limit
celery -A config worker --max-memory-per-child=200000
```

## Production Best Practices

### 1. Use Supervisord

```ini
[program:celery_worker]
command=celery -A config worker --loglevel=info
directory=/app
user=celery
autostart=true
autorestart=true
redirect_stderr=true
stdout_logfile=/var/log/celery/worker.log

[program:celery_beat]
command=celery -A config beat --loglevel=info
directory=/app
user=celery
autostart=true
autorestart=true
redirect_stderr=true
stdout_logfile=/var/log/celery/beat.log
```

### 2. Multiple Workers

```bash
# Start 4 workers
celery multi start w1 w2 w3 w4 -A config
```

### 3. Rate Limiting

```python
@shared_task(rate_limit='10/m')  # 10 per minute
def my_task():
    pass
```

### 4. Task Priorities

```python
task.apply_async(priority=10)  # Higher number = higher priority
```

### 5. Monitoring Alerts

Set up alerts for:
- Worker offline
- Queue length > threshold
- Failed task rate > threshold
- Memory usage > 80%

## Security

### 1. Authentication

```python
# Require API key for task management
CELERY_TASK_ROUTES = {
    'core.tasks.*': {'queue': 'sync', 'routing_key': 'sync'},
}
```

### 2. Task Whitelisting

Only allow specific tasks via API (already implemented in `task_api.py`).

### 3. Redis Security

```bash
# Set Redis password
requirepass your_strong_password

# Update broker URL
CELERY_BROKER_URL = 'redis://:password@localhost:6379/0'
```

## Performance Tuning

### 1. Optimize Worker Count

```bash
# CPU-bound tasks
workers = cpu_count

# I/O-bound tasks
workers = cpu_count * 2
```

### 2. Prefetch Multiplier

```python
CELERY_WORKER_PREFETCH_MULTIPLIER = 4  # Default
```

### 3. Result Backend Optimization

```python
CELERY_RESULT_EXPIRES = 3600  # Expire after 1 hour
CELERY_TASK_IGNORE_RESULT = True  # For tasks without results
```

## Resources

- [Celery Documentation](https://docs.celeryproject.org/)
- [Flower Documentation](https://flower.readthedocs.io/)
- [Redis Documentation](https://redis.io/documentation)
