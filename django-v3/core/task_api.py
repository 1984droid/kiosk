"""
Task Management API
Monitor and control background tasks via REST API
"""

from celery import current_app
from celery.result import AsyncResult
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from datetime import timedelta


@api_view(['GET'])
def task_status(request, task_id):
    """
    Get status of a background task

    GET /api/v1/tasks/{task_id}/

    Response:
    {
        "task_id": "abc123...",
        "status": "PENDING|STARTED|SUCCESS|FAILURE|RETRY",
        "result": {...},
        "progress": {"current": 50, "total": 100}
    }
    """
    result = AsyncResult(task_id)

    response_data = {
        'task_id': task_id,
        'status': result.state,
        'result': None,
    }

    if result.state == 'PENDING':
        response_data['message'] = 'Task is waiting to be executed'

    elif result.state == 'STARTED':
        response_data['message'] = 'Task has started'

    elif result.state == 'PROGRESS':
        response_data['progress'] = result.info
        response_data['message'] = 'Task is in progress'

    elif result.state == 'SUCCESS':
        response_data['result'] = result.result
        response_data['completed_at'] = result.date_done.isoformat() if result.date_done else None

    elif result.state == 'FAILURE':
        response_data['error'] = str(result.info)
        response_data['traceback'] = result.traceback

    elif result.state == 'RETRY':
        response_data['message'] = 'Task is being retried'
        response_data['retry_count'] = result.info.get('retries', 0) if result.info else 0

    return Response(response_data)


@api_view(['GET'])
def active_tasks(request):
    """
    List all active tasks

    GET /api/v1/tasks/active/

    Response:
    {
        "active": [...],
        "scheduled": [...],
        "reserved": [...]
    }
    """
    # Get active workers
    inspect = current_app.control.inspect()

    active = inspect.active()
    scheduled = inspect.scheduled()
    reserved = inspect.reserved()

    return Response({
        'active': active or {},
        'scheduled': scheduled or {},
        'reserved': reserved or {},
        'timestamp': timezone.now().isoformat(),
    })


@api_view(['GET'])
def worker_stats(request):
    """
    Get worker statistics

    GET /api/v1/tasks/workers/

    Response:
    {
        "workers": {...},
        "stats": {...}
    }
    """
    inspect = current_app.control.inspect()

    stats = inspect.stats()
    registered = inspect.registered()
    active_queues = inspect.active_queues()

    return Response({
        'stats': stats or {},
        'registered_tasks': registered or {},
        'active_queues': active_queues or {},
        'timestamp': timezone.now().isoformat(),
    })


@api_view(['POST'])
def trigger_task(request):
    """
    Manually trigger a background task

    POST /api/v1/tasks/trigger/

    Body:
    {
        "task": "core.tasks.sync_all_excede_data",
        "args": [],
        "kwargs": {"days": 7}
    }

    Response:
    {
        "task_id": "abc123...",
        "status": "PENDING",
        "task_name": "core.tasks.sync_all_excede_data"
    }
    """
    task_name = request.data.get('task')
    args = request.data.get('args', [])
    kwargs = request.data.get('kwargs', {})

    if not task_name:
        return Response(
            {'error': 'task parameter is required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Whitelist of allowed tasks to trigger manually
    allowed_tasks = [
        'core.tasks.sync_all_excede_data',
        'core.tasks.sync_tables_parallel',
        'core.tasks.generate_daily_reports',
        'core.tasks.generate_monthly_report',
        'core.tasks.warm_cache_all',
        'core.tasks.batch_export_data',
    ]

    if task_name not in allowed_tasks:
        return Response(
            {'error': 'Task not allowed to be triggered manually'},
            status=status.HTTP_403_FORBIDDEN
        )

    # Get task from Celery registry
    try:
        task = current_app.tasks[task_name]
    except KeyError:
        return Response(
            {'error': f'Task {task_name} not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    # Execute task asynchronously
    result = task.apply_async(args=args, kwargs=kwargs)

    return Response({
        'task_id': result.id,
        'status': result.state,
        'task_name': task_name,
        'message': 'Task has been queued for execution',
    }, status=status.HTTP_202_ACCEPTED)


@api_view(['POST'])
def cancel_task(request, task_id):
    """
    Cancel a running task

    POST /api/v1/tasks/{task_id}/cancel/

    Response:
    {
        "task_id": "abc123...",
        "status": "REVOKED",
        "message": "Task cancelled successfully"
    }
    """
    # Revoke task
    current_app.control.revoke(task_id, terminate=True)

    result = AsyncResult(task_id)

    return Response({
        'task_id': task_id,
        'status': result.state,
        'message': 'Task has been cancelled',
    })


@api_view(['GET'])
def task_history(request):
    """
    Get recent task execution history

    GET /api/v1/tasks/history/?hours=24&limit=100

    Response:
    {
        "tasks": [...],
        "total": 150
    }
    """
    # This would typically query a results backend or database
    # For now, return active/scheduled tasks

    inspect = current_app.control.inspect()

    active = inspect.active() or {}
    scheduled = inspect.scheduled() or {}

    tasks = []

    # Flatten active tasks
    for worker, worker_tasks in active.items():
        for task in worker_tasks:
            tasks.append({
                'task_id': task['id'],
                'task_name': task['name'],
                'status': 'ACTIVE',
                'worker': worker,
                'started_at': task.get('time_start'),
            })

    # Flatten scheduled tasks
    for worker, worker_tasks in scheduled.items():
        for task in worker_tasks:
            tasks.append({
                'task_id': task['request']['id'],
                'task_name': task['request']['name'],
                'status': 'SCHEDULED',
                'worker': worker,
                'scheduled_at': task.get('eta'),
            })

    return Response({
        'tasks': tasks,
        'total': len(tasks),
        'timestamp': timezone.now().isoformat(),
    })


@api_view(['GET'])
def scheduled_tasks(request):
    """
    Get list of periodic scheduled tasks

    GET /api/v1/tasks/scheduled/

    Response:
    {
        "tasks": [
            {
                "name": "sync-excede-data-hourly",
                "task": "core.tasks.sync_all_excede_data",
                "schedule": "crontab(minute=0)"
            }
        ]
    }
    """
    from config.celery import app

    schedule = app.conf.beat_schedule

    tasks = []
    for name, config in schedule.items():
        tasks.append({
            'name': name,
            'task': config['task'],
            'schedule': str(config['schedule']),
            'options': config.get('options', {}),
        })

    return Response({
        'tasks': tasks,
        'total': len(tasks),
    })


@api_view(['POST'])
def run_scheduled_task(request, task_name):
    """
    Manually run a scheduled task

    POST /api/v1/tasks/scheduled/{task_name}/run/

    Response:
    {
        "task_id": "abc123...",
        "message": "Task started successfully"
    }
    """
    from config.celery import app

    schedule = app.conf.beat_schedule

    if task_name not in schedule:
        return Response(
            {'error': f'Scheduled task {task_name} not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    task_config = schedule[task_name]
    task = current_app.tasks[task_config['task']]

    # Run task
    result = task.apply_async()

    return Response({
        'task_id': result.id,
        'task_name': task_config['task'],
        'message': 'Scheduled task started manually',
    }, status=status.HTTP_202_ACCEPTED)


@api_view(['GET'])
def queue_stats(request):
    """
    Get queue statistics

    GET /api/v1/tasks/queues/

    Response:
    {
        "queues": {
            "celery": {"length": 5},
            "sync": {"length": 2}
        }
    }
    """
    from celery import current_app as celery_app

    # Get queue lengths from broker
    with celery_app.connection_or_acquire() as conn:
        queues = {}

        queue_names = ['celery', 'sync', 'reports', 'webhooks', 'notifications']

        for queue_name in queue_names:
            try:
                from kombu import Queue
                queue = Queue(queue_name)
                length = queue(conn.channel()).queue_declare(passive=True).message_count
                queues[queue_name] = {
                    'length': length,
                    'name': queue_name,
                }
            except Exception as e:
                queues[queue_name] = {
                    'error': str(e),
                    'name': queue_name,
                }

    return Response({
        'queues': queues,
        'timestamp': timezone.now().isoformat(),
    })
