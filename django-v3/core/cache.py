"""
Production-Grade Caching Layer for Excede API
Provides automatic caching, invalidation, and warming utilities
"""

import hashlib
import json
from functools import wraps
from django.core.cache import cache
from django.conf import settings
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from rest_framework.response import Response


# Cache key prefixes for organization
CACHE_PREFIX = "excede_api"
CACHE_VERSION = "v1"


class CacheKeyBuilder:
    """Build consistent cache keys across the application"""

    @staticmethod
    def build_key(namespace, *args, **kwargs):
        """
        Build a cache key from namespace and parameters

        Example:
            build_key('branch', 'list', brn_id='120')
            -> 'excede_api:v1:branch:list:brn_id=120'
        """
        parts = [CACHE_PREFIX, CACHE_VERSION, namespace]

        # Add positional args
        parts.extend(str(arg) for arg in args)

        # Add sorted kwargs for consistency
        if kwargs:
            sorted_kwargs = sorted(kwargs.items())
            kwargs_str = "&".join(f"{k}={v}" for k, v in sorted_kwargs)
            parts.append(hashlib.md5(kwargs_str.encode()).hexdigest()[:8])

        return ":".join(parts)

    @staticmethod
    def build_list_key(model_name, **filters):
        """Build cache key for list endpoints"""
        return CacheKeyBuilder.build_key(model_name, "list", **filters)

    @staticmethod
    def build_detail_key(model_name, pk):
        """Build cache key for detail endpoints"""
        return CacheKeyBuilder.build_key(model_name, "detail", str(pk))

    @staticmethod
    def build_stats_key(model_name, pk, **params):
        """Build cache key for stats endpoints"""
        return CacheKeyBuilder.build_key(model_name, "stats", str(pk), **params)


class CacheTimeouts:
    """Centralized cache timeout configuration"""

    # Master data - rarely changes
    BRANCH = 60 * 60  # 1 hour
    EMPLOYEE = 60 * 30  # 30 minutes
    CUSTOMER = 60 * 30  # 30 minutes

    # Transactional data - changes frequently
    SERVICE_ORDER = 60 * 5  # 5 minutes
    PARTS_ORDER = 60 * 5  # 5 minutes
    PARTS_TRANSFER = 60 * 5  # 5 minutes
    EMPLOYEE_PUNCH = 60 * 2  # 2 minutes (for real-time clock-in/out)

    # Aggregated stats - moderate caching
    STATS = 60 * 10  # 10 minutes

    # List endpoints (with filters) - shorter cache
    LIST = 60 * 3  # 3 minutes

    # API keys - longer cache since checked on every request
    API_KEY = 60 * 5  # 5 minutes (already implemented in authentication)


def cache_response(timeout=None, key_builder=None):
    """
    Decorator to cache DRF view responses

    Usage:
        @cache_response(timeout=300, key_builder=lambda self, request, *args, **kwargs: f"custom_key_{kwargs.get('pk')}")
        def retrieve(self, request, *args, **kwargs):
            ...
    """
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(self, request, *args, **kwargs):
            # Build cache key
            if key_builder:
                cache_key = key_builder(self, request, *args, **kwargs)
            else:
                # Default: use view name + pk + query params
                view_name = self.__class__.__name__
                pk = kwargs.get('pk', kwargs.get('brn_id', kwargs.get('emp_id', kwargs.get('cus_id', ''))))
                query_params = dict(request.query_params)
                cache_key = CacheKeyBuilder.build_key(view_name, str(pk), **query_params)

            # Try to get from cache
            cached_response = cache.get(cache_key)
            if cached_response is not None:
                # Add cache hit header for debugging
                if isinstance(cached_response, Response):
                    cached_response['X-Cache'] = 'HIT'
                    return cached_response
                # If cached data is dict, create new Response
                response = Response(cached_response)
                response['X-Cache'] = 'HIT'
                return response

            # Cache miss - execute view
            response = view_func(self, request, *args, **kwargs)

            # Cache successful responses only
            if hasattr(response, 'status_code') and 200 <= response.status_code < 300:
                cache_timeout = timeout or CacheTimeouts.LIST
                if hasattr(response, 'data'):
                    cache.set(cache_key, response.data, cache_timeout)
                else:
                    cache.set(cache_key, response, cache_timeout)
                response['X-Cache'] = 'MISS'

            return response

        return wrapper
    return decorator


def invalidate_cache(model_name, pk=None):
    """
    Invalidate all cache keys related to a model

    Args:
        model_name: Name of the model (e.g., 'branch', 'service_order')
        pk: Primary key of the instance (optional - if None, invalidates all)
    """
    # Invalidate detail cache
    if pk:
        detail_key = CacheKeyBuilder.build_detail_key(model_name, pk)
        cache.delete(detail_key)

    # Invalidate list cache (pattern-based deletion)
    # Note: Redis supports pattern deletion, but memcached doesn't
    # For production, consider using cache versioning instead
    list_pattern = f"{CACHE_PREFIX}:{CACHE_VERSION}:{model_name}:list:*"

    # For now, we'll use cache versioning by incrementing a counter
    version_key = f"{CACHE_PREFIX}:{CACHE_VERSION}:{model_name}:version"
    try:
        cache.incr(version_key, delta=1)
    except ValueError:
        # Key doesn't exist yet, initialize it
        cache.set(version_key, 1, timeout=None)


def invalidate_related_caches(model_name, instance):
    """
    Invalidate caches for related models

    Example: When a ServiceOrder is updated, invalidate Branch stats
    """
    invalidate_cache(model_name, instance.pk)

    # Invalidate related model caches
    if model_name == 'serviceorder':
        # Invalidate branch stats when service order changes
        if hasattr(instance, 'brn_id'):
            invalidate_cache('branch', instance.brn_id.brn_id)
            stats_key = CacheKeyBuilder.build_stats_key('branch', instance.brn_id.brn_id)
            cache.delete(stats_key)

    elif model_name == 'employeepunch':
        # Invalidate employee stats when punch changes
        if hasattr(instance, 'emp_id'):
            invalidate_cache('employee', instance.emp_id.emp_id)

    elif model_name == 'partsorder':
        # Invalidate branch stats when parts order changes
        if hasattr(instance, 'brn_id'):
            invalidate_cache('branch', instance.brn_id.brn_id)


class CacheWarmer:
    """
    Utilities to pre-warm cache with frequently accessed data
    """

    @staticmethod
    def warm_branches():
        """Pre-cache all branches"""
        from .models import Branch
        from .serializers import BranchSerializer

        branches = Branch.objects.all()
        for branch in branches:
            cache_key = CacheKeyBuilder.build_detail_key('branch', branch.brn_id)
            serializer = BranchSerializer(branch)
            cache.set(cache_key, serializer.data, CacheTimeouts.BRANCH)

        return f"Warmed {branches.count()} branches"

    @staticmethod
    def warm_employees():
        """Pre-cache active employees"""
        from .models import Employee
        from .serializers import EmployeeSerializer

        employees = Employee.objects.filter(active=True).select_related('brn_id')
        count = 0
        for employee in employees:
            cache_key = CacheKeyBuilder.build_detail_key('employee', employee.emp_id)
            serializer = EmployeeSerializer(employee)
            cache.set(cache_key, serializer.data, CacheTimeouts.EMPLOYEE)
            count += 1

        return f"Warmed {count} active employees"

    @staticmethod
    def warm_all():
        """Warm all critical caches"""
        results = []
        results.append(CacheWarmer.warm_branches())
        results.append(CacheWarmer.warm_employees())
        return results


# ============================================================================
# SIGNAL HANDLERS FOR AUTOMATIC CACHE INVALIDATION
# ============================================================================

@receiver(post_save, sender='core.Branch')
def invalidate_branch_cache(sender, instance, **kwargs):
    """Invalidate branch cache when branch is saved"""
    invalidate_cache('branch', instance.brn_id)


@receiver(post_delete, sender='core.Branch')
def invalidate_branch_cache_on_delete(sender, instance, **kwargs):
    """Invalidate branch cache when branch is deleted"""
    invalidate_cache('branch', instance.brn_id)


@receiver(post_save, sender='core.Employee')
def invalidate_employee_cache(sender, instance, **kwargs):
    """Invalidate employee cache when employee is saved"""
    invalidate_cache('employee', instance.emp_id)


@receiver(post_delete, sender='core.Employee')
def invalidate_employee_cache_on_delete(sender, instance, **kwargs):
    """Invalidate employee cache when employee is deleted"""
    invalidate_cache('employee', instance.emp_id)


@receiver(post_save, sender='core.Customer')
def invalidate_customer_cache(sender, instance, **kwargs):
    """Invalidate customer cache when customer is saved"""
    invalidate_cache('customer', instance.cus_id)


@receiver(post_delete, sender='core.Customer')
def invalidate_customer_cache_on_delete(sender, instance, **kwargs):
    """Invalidate customer cache when customer is deleted"""
    invalidate_cache('customer', instance.cus_id)


@receiver(post_save, sender='core.ServiceOrder')
def invalidate_service_order_cache(sender, instance, **kwargs):
    """Invalidate service order and related caches when service order is saved"""
    invalidate_related_caches('serviceorder', instance)


@receiver(post_delete, sender='core.ServiceOrder')
def invalidate_service_order_cache_on_delete(sender, instance, **kwargs):
    """Invalidate service order cache when service order is deleted"""
    invalidate_related_caches('serviceorder', instance)


@receiver(post_save, sender='core.EmployeePunch')
def invalidate_employee_punch_cache(sender, instance, **kwargs):
    """Invalidate employee punch cache when punch is saved"""
    invalidate_related_caches('employeepunch', instance)


@receiver(post_delete, sender='core.EmployeePunch')
def invalidate_employee_punch_cache_on_delete(sender, instance, **kwargs):
    """Invalidate employee punch cache when punch is deleted"""
    invalidate_related_caches('employeepunch', instance)


@receiver(post_save, sender='core.PartsOrder')
def invalidate_parts_order_cache(sender, instance, **kwargs):
    """Invalidate parts order cache when parts order is saved"""
    invalidate_related_caches('partsorder', instance)


@receiver(post_delete, sender='core.PartsOrder')
def invalidate_parts_order_cache_on_delete(sender, instance, **kwargs):
    """Invalidate parts order cache when parts order is deleted"""
    invalidate_related_caches('partsorder', instance)


# ============================================================================
# CACHE STATISTICS AND MONITORING
# ============================================================================

class CacheStats:
    """Track cache performance metrics"""

    @staticmethod
    def get_stats():
        """Get cache statistics"""
        stats_key = f"{CACHE_PREFIX}:stats"
        stats = cache.get(stats_key, {
            'hits': 0,
            'misses': 0,
            'hit_rate': 0.0
        })
        return stats

    @staticmethod
    def record_hit():
        """Record a cache hit"""
        stats_key = f"{CACHE_PREFIX}:stats"
        stats = CacheStats.get_stats()
        stats['hits'] += 1
        total = stats['hits'] + stats['misses']
        stats['hit_rate'] = stats['hits'] / total if total > 0 else 0.0
        cache.set(stats_key, stats, 60 * 60 * 24)  # 24 hours

    @staticmethod
    def record_miss():
        """Record a cache miss"""
        stats_key = f"{CACHE_PREFIX}:stats"
        stats = CacheStats.get_stats()
        stats['misses'] += 1
        total = stats['hits'] + stats['misses']
        stats['hit_rate'] = stats['hits'] / total if total > 0 else 0.0
        cache.set(stats_key, stats, 60 * 60 * 24)  # 24 hours

    @staticmethod
    def reset_stats():
        """Reset cache statistics"""
        stats_key = f"{CACHE_PREFIX}:stats"
        cache.delete(stats_key)
