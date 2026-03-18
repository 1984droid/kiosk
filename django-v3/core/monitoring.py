"""
Production-Grade Monitoring and Metrics Collection
Real-time performance monitoring, request tracking, and system health metrics
"""

import time
import uuid
import psutil
import logging
from datetime import datetime, timedelta
from django.utils import timezone
from django.core.cache import cache
from django.db import connection
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny

# Loggers
api_logger = logging.getLogger('core.api')
performance_logger = logging.getLogger('core.performance')


class RequestMonitoringMiddleware:
    """
    Middleware to monitor all API requests
    Tracks performance, errors, and adds correlation IDs
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Generate correlation ID for request tracking
        request_id = str(uuid.uuid4())
        request.request_id = request_id

        # Record request start time
        start_time = time.time()
        request.start_time = start_time

        # Get client IP
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip_address = x_forwarded_for.split(',')[0].strip()
        else:
            ip_address = request.META.get('REMOTE_ADDR')
        request.client_ip = ip_address

        # Log request
        api_logger.info(
            f"Request started: {request.method} {request.path}",
            extra={
                'request_id': request_id,
                'method': request.method,
                'endpoint': request.path,
                'ip_address': ip_address,
                'user_agent': request.META.get('HTTP_USER_AGENT', ''),
            }
        )

        # Process request
        response = self.get_response(request)

        # Calculate request duration
        duration_ms = int((time.time() - start_time) * 1000)

        # Add correlation ID to response headers
        response['X-Request-ID'] = request_id
        response['X-Response-Time'] = f"{duration_ms}ms"

        # Log response
        api_logger.info(
            f"Request completed: {request.method} {request.path} - {response.status_code} ({duration_ms}ms)",
            extra={
                'request_id': request_id,
                'method': request.method,
                'endpoint': request.path,
                'status_code': response.status_code,
                'duration_ms': duration_ms,
                'ip_address': ip_address,
            }
        )

        # Log slow requests (> 1 second)
        if duration_ms > 1000:
            performance_logger.warning(
                f"Slow request detected: {request.method} {request.path} took {duration_ms}ms",
                extra={
                    'request_id': request_id,
                    'duration_ms': duration_ms,
                    'endpoint': request.path,
                    'method': request.method,
                }
            )

        # Track metrics
        self._track_metrics(request, response, duration_ms)

        return response

    def _track_metrics(self, request, response, duration_ms):
        """Track request metrics in cache"""
        metrics_key = 'api:metrics:requests'
        metrics = cache.get(metrics_key, {
            'total_requests': 0,
            'total_errors': 0,
            'total_duration_ms': 0,
            'avg_duration_ms': 0,
            'requests_by_endpoint': {},
            'requests_by_status': {},
            'slow_requests': 0,
        })

        # Increment counters
        metrics['total_requests'] += 1
        metrics['total_duration_ms'] += duration_ms
        metrics['avg_duration_ms'] = metrics['total_duration_ms'] // metrics['total_requests']

        # Track by endpoint
        endpoint = request.path
        if endpoint not in metrics['requests_by_endpoint']:
            metrics['requests_by_endpoint'][endpoint] = 0
        metrics['requests_by_endpoint'][endpoint] += 1

        # Track by status code
        status = response.status_code
        if status not in metrics['requests_by_status']:
            metrics['requests_by_status'][status] = 0
        metrics['requests_by_status'][status] += 1

        # Track errors
        if status >= 400:
            metrics['total_errors'] += 1

        # Track slow requests
        if duration_ms > 1000:
            metrics['slow_requests'] += 1

        # Save metrics (expire after 1 hour)
        cache.set(metrics_key, metrics, 3600)


class PerformanceMonitor:
    """Monitor system and database performance"""

    @staticmethod
    def get_system_metrics():
        """Get system resource metrics"""
        try:
            cpu_percent = psutil.cpu_percent(interval=0.1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')

            return {
                'cpu': {
                    'percent': cpu_percent,
                    'count': psutil.cpu_count(),
                },
                'memory': {
                    'total_mb': memory.total // (1024 * 1024),
                    'available_mb': memory.available // (1024 * 1024),
                    'percent': memory.percent,
                },
                'disk': {
                    'total_gb': disk.total // (1024 * 1024 * 1024),
                    'free_gb': disk.free // (1024 * 1024 * 1024),
                    'percent': disk.percent,
                },
            }
        except Exception as e:
            performance_logger.error(f"Error getting system metrics: {e}")
            return None

    @staticmethod
    def get_database_metrics():
        """Get database connection and query metrics"""
        try:
            # Get number of queries executed
            queries_count = len(connection.queries)

            # Test database connection
            with connection.cursor() as cursor:
                start = time.time()
                cursor.execute("SELECT 1")
                db_latency_ms = int((time.time() - start) * 1000)

            return {
                'queries_count': queries_count,
                'latency_ms': db_latency_ms,
                'vendor': connection.vendor,
            }
        except Exception as e:
            performance_logger.error(f"Error getting database metrics: {e}")
            return None

    @staticmethod
    def get_cache_metrics():
        """Get cache performance metrics"""
        from core.cache import CacheStats

        try:
            stats = CacheStats.get_stats()

            # Test cache connection
            cache_key = 'health:check:cache'
            start = time.time()
            cache.set(cache_key, 'ok', 10)
            cache_write_latency_ms = int((time.time() - start) * 1000)

            start = time.time()
            cache.get(cache_key)
            cache_read_latency_ms = int((time.time() - start) * 1000)

            return {
                'hits': stats['hits'],
                'misses': stats['misses'],
                'hit_rate': f"{stats['hit_rate']:.2%}",
                'write_latency_ms': cache_write_latency_ms,
                'read_latency_ms': cache_read_latency_ms,
            }
        except Exception as e:
            performance_logger.error(f"Error getting cache metrics: {e}")
            return None

    @staticmethod
    def get_api_metrics():
        """Get API request metrics"""
        metrics_key = 'api:metrics:requests'
        metrics = cache.get(metrics_key, {})

        # Get top endpoints by request count
        top_endpoints = {}
        if 'requests_by_endpoint' in metrics:
            sorted_endpoints = sorted(
                metrics['requests_by_endpoint'].items(),
                key=lambda x: x[1],
                reverse=True
            )
            top_endpoints = dict(sorted_endpoints[:10])

        return {
            'total_requests': metrics.get('total_requests', 0),
            'total_errors': metrics.get('total_errors', 0),
            'avg_duration_ms': metrics.get('avg_duration_ms', 0),
            'slow_requests': metrics.get('slow_requests', 0),
            'top_endpoints': top_endpoints,
            'status_codes': metrics.get('requests_by_status', {}),
        }


# ============================================================================
# HEALTH CHECK ENDPOINTS
# ============================================================================

@api_view(['GET'])
@permission_classes([])  # Public endpoint
def health_check(request):
    """
    Basic health check endpoint
    Returns 200 if API is responsive
    """
    return Response({
        'status': 'healthy',
        'timestamp': timezone.now().isoformat(),
        'service': 'Excede Backend API',
        'version': '3.0.0',
    })


@api_view(['GET'])
@permission_classes([])  # Public endpoint
def health_detailed(request):
    """
    Detailed health check with all subsystems
    Returns status of database, cache, and system resources
    """
    health_status = {
        'status': 'healthy',
        'timestamp': timezone.now().isoformat(),
        'checks': {},
    }

    # Check database
    try:
        from core.models import Branch
        Branch.objects.first()
        health_status['checks']['database'] = {
            'status': 'healthy',
            'latency_ms': PerformanceMonitor.get_database_metrics().get('latency_ms', 0)
        }
    except Exception as e:
        health_status['status'] = 'unhealthy'
        health_status['checks']['database'] = {
            'status': 'unhealthy',
            'error': str(e)
        }

    # Check cache
    try:
        cache.set('health:check', 'ok', 10)
        cache.get('health:check')
        health_status['checks']['cache'] = {'status': 'healthy'}
    except Exception as e:
        health_status['status'] = 'degraded'
        health_status['checks']['cache'] = {
            'status': 'unhealthy',
            'error': str(e)
        }

    # Check system resources
    try:
        system_metrics = PerformanceMonitor.get_system_metrics()
        if system_metrics:
            # Mark as degraded if CPU > 90% or Memory > 90%
            if system_metrics['cpu']['percent'] > 90 or system_metrics['memory']['percent'] > 90:
                health_status['status'] = 'degraded'

            health_status['checks']['system'] = {
                'status': 'healthy' if health_status['status'] != 'degraded' else 'degraded',
                'cpu_percent': system_metrics['cpu']['percent'],
                'memory_percent': system_metrics['memory']['percent'],
            }
    except Exception as e:
        health_status['checks']['system'] = {
            'status': 'unknown',
            'error': str(e)
        }

    # Set appropriate HTTP status code
    status_code = 200 if health_status['status'] == 'healthy' else 503

    return Response(health_status, status=status_code)


@api_view(['GET'])
def metrics_dashboard(request):
    """
    API metrics dashboard
    Requires authentication
    """
    return Response({
        'timestamp': timezone.now().isoformat(),
        'system': PerformanceMonitor.get_system_metrics(),
        'database': PerformanceMonitor.get_database_metrics(),
        'cache': PerformanceMonitor.get_cache_metrics(),
        'api': PerformanceMonitor.get_api_metrics(),
    })


# ============================================================================
# PERFORMANCE TRACKING DECORATOR
# ============================================================================

def track_performance(operation_name):
    """
    Decorator to track performance of specific operations

    Usage:
        @track_performance('sync_service_orders')
        def sync_service_orders():
            ...
    """
    def decorator(func):
        def wrapper(*args, **kwargs):
            start_time = time.time()
            error = None
            result = None

            try:
                result = func(*args, **kwargs)
                return result
            except Exception as e:
                error = str(e)
                raise
            finally:
                duration_ms = int((time.time() - start_time) * 1000)

                # Log performance
                log_data = {
                    'operation': operation_name,
                    'duration_ms': duration_ms,
                    'timestamp': timezone.now().isoformat(),
                }

                if error:
                    log_data['error'] = error
                    performance_logger.error(f"Operation failed: {operation_name}", extra=log_data)
                else:
                    performance_logger.info(f"Operation completed: {operation_name}", extra=log_data)

                # Track in cache
                metrics_key = f'performance:operation:{operation_name}'
                operation_metrics = cache.get(metrics_key, {
                    'count': 0,
                    'total_duration_ms': 0,
                    'avg_duration_ms': 0,
                    'errors': 0,
                })

                operation_metrics['count'] += 1
                operation_metrics['total_duration_ms'] += duration_ms
                operation_metrics['avg_duration_ms'] = operation_metrics['total_duration_ms'] // operation_metrics['count']
                if error:
                    operation_metrics['errors'] += 1

                cache.set(metrics_key, operation_metrics, 3600)

        return wrapper
    return decorator
