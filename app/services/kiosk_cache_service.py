# app/services/kiosk_cache_service.py
"""
Caching layer for kiosk dashboard data

Caches computed dashboard results to avoid repeated expensive queries.
Cache is automatically invalidated based on configurable TTL.
"""
import logging
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class CacheEntry:
    """A single cache entry with timestamp"""
    data: Any
    timestamp: datetime


class KioskCacheService:
    """Simple in-memory cache for kiosk dashboard data"""

    def __init__(self, default_ttl_seconds: int = 60):
        """
        Initialize cache service

        Args:
            default_ttl_seconds: Time-to-live for cache entries (default 60 seconds)
        """
        self._cache: Dict[str, CacheEntry] = {}
        self._default_ttl = default_ttl_seconds
        logger.info(f"KioskCacheService initialized with TTL={default_ttl_seconds}s")

    def get(self, key: str, ttl_seconds: Optional[int] = None) -> Optional[Any]:
        """
        Get cached data if available and not expired

        Args:
            key: Cache key
            ttl_seconds: Override default TTL for this lookup

        Returns:
            Cached data or None if expired/missing
        """
        if key not in self._cache:
            logger.debug(f"Cache MISS: {key}")
            return None

        entry = self._cache[key]
        ttl = ttl_seconds if ttl_seconds is not None else self._default_ttl
        age = (datetime.now() - entry.timestamp).total_seconds()

        if age > ttl:
            logger.debug(f"Cache EXPIRED: {key} (age={age:.1f}s, ttl={ttl}s)")
            del self._cache[key]
            return None

        logger.debug(f"Cache HIT: {key} (age={age:.1f}s)")
        return entry.data

    def set(self, key: str, data: Any) -> None:
        """
        Store data in cache

        Args:
            key: Cache key
            data: Data to cache
        """
        self._cache[key] = CacheEntry(data=data, timestamp=datetime.now())
        logger.debug(f"Cache SET: {key}")

    def invalidate(self, key: str) -> None:
        """
        Invalidate a specific cache entry

        Args:
            key: Cache key to invalidate
        """
        if key in self._cache:
            del self._cache[key]
            logger.debug(f"Cache INVALIDATE: {key}")

    def invalidate_pattern(self, pattern: str) -> None:
        """
        Invalidate all cache entries matching a pattern

        Args:
            pattern: String pattern to match in keys
        """
        keys_to_delete = [k for k in self._cache.keys() if pattern in k]
        for key in keys_to_delete:
            del self._cache[key]
        if keys_to_delete:
            logger.debug(f"Cache INVALIDATE_PATTERN: {pattern} ({len(keys_to_delete)} keys)")

    def clear(self) -> None:
        """Clear all cache entries"""
        count = len(self._cache)
        self._cache.clear()
        logger.info(f"Cache CLEARED: {count} entries")

    def get_stats(self) -> Dict[str, Any]:
        """Get cache statistics"""
        now = datetime.now()
        entries = [
            {
                "key": key,
                "age_seconds": (now - entry.timestamp).total_seconds(),
                "timestamp": entry.timestamp.isoformat(),
            }
            for key, entry in self._cache.items()
        ]

        return {
            "total_entries": len(self._cache),
            "entries": entries,
            "default_ttl_seconds": self._default_ttl,
        }
