# app/services/redis_cache_service.py
"""
Redis-based cache service for multi-worker deployments

Provides shared caching across all Gunicorn workers.
"""
import redis
import json
import logging
from typing import Any, Optional
from datetime import datetime, date

logger = logging.getLogger(__name__)


class RedisCacheService:
    """Redis-based cache service - shared across all workers!"""

    def __init__(
        self,
        host: str = 'localhost',
        port: int = 6379,
        db: int = 0,
        default_ttl: int = 7200,
        password: Optional[str] = None
    ):
        """
        Initialize Redis cache service

        Args:
            host: Redis host (default: localhost)
            port: Redis port (default: 6379)
            db: Redis database number (default: 0)
            default_ttl: Default TTL in seconds (default: 60)
            password: Redis password if authentication is enabled
        """
        try:
            self.redis = redis.Redis(
                host=host,
                port=port,
                db=db,
                password=password,
                decode_responses=True,
                socket_connect_timeout=2,
                socket_timeout=2,
                retry_on_timeout=True
            )
            # Test connection
            self.redis.ping()
            self.default_ttl = default_ttl
            logger.info(f"✅ RedisCacheService connected (host={host}, port={port}, db={db}, ttl={default_ttl}s)")
        except redis.ConnectionError as e:
            logger.error(f"❌ Failed to connect to Redis: {e}")
            logger.error("Falling back to in-memory cache")
            self.redis = None
            self.default_ttl = default_ttl

    def get(self, key: str, ttl_seconds: Optional[int] = None) -> Optional[Any]:
        """
        Get cached data

        Args:
            key: Cache key
            ttl_seconds: Not used for get, just for API compatibility

        Returns:
            Cached data or None if not found/expired
        """
        if not self.redis:
            return None

        try:
            data = self.redis.get(f"kiosk:{key}")
            if data:
                logger.debug(f"Cache HIT (Redis): {key}")
                return json.loads(data)
            logger.debug(f"Cache MISS (Redis): {key}")
            return None
        except redis.RedisError as e:
            logger.warning(f"Redis get failed for key '{key}': {e}")
            return None
        except json.JSONDecodeError as e:
            logger.warning(f"Failed to decode cached data for key '{key}': {e}")
            return None

    def set(self, key: str, data: Any, ttl_seconds: Optional[int] = None) -> None:
        """
        Store data in cache

        Args:
            key: Cache key
            data: Data to cache (must be JSON serializable)
            ttl_seconds: Time to live in seconds (default: default_ttl)
        """
        if not self.redis:
            return

        try:
            ttl = ttl_seconds if ttl_seconds is not None else self.default_ttl

            # Serialize data with datetime handling
            json_data = json.dumps(data, default=self._json_serializer)

            self.redis.setex(
                f"kiosk:{key}",
                ttl,
                json_data
            )
            logger.info(f"Cache SET (Redis): {key} (ttl={ttl}s)")
        except redis.RedisError as e:
            logger.error(f"Redis set failed for key '{key}': {e}", exc_info=True)
        except (TypeError, ValueError) as e:
            logger.error(f"Failed to serialize data for key '{key}': {e}", exc_info=True)
        except Exception as e:
            logger.error(f"Unexpected error setting cache for key '{key}': {e}", exc_info=True)

    def invalidate(self, key: str) -> None:
        """
        Invalidate a specific cache entry

        Args:
            key: Cache key to invalidate
        """
        if not self.redis:
            return

        try:
            self.redis.delete(f"kiosk:{key}")
            logger.debug(f"Cache INVALIDATE (Redis): {key}")
        except redis.RedisError as e:
            logger.warning(f"Redis delete failed for key '{key}': {e}")

    def invalidate_pattern(self, pattern: str) -> None:
        """
        Invalidate all cache entries matching a pattern

        Args:
            pattern: Pattern to match in keys
        """
        if not self.redis:
            return

        try:
            keys = self.redis.keys(f"kiosk:*{pattern}*")
            if keys:
                self.redis.delete(*keys)
                logger.debug(f"Cache INVALIDATE_PATTERN (Redis): {pattern} ({len(keys)} keys)")
        except redis.RedisError as e:
            logger.warning(f"Redis pattern delete failed for pattern '{pattern}': {e}")

    def clear(self) -> None:
        """Clear all kiosk cache entries"""
        if not self.redis:
            return

        try:
            keys = self.redis.keys("kiosk:*")
            if keys:
                self.redis.delete(*keys)
                logger.info(f"Cache CLEARED (Redis): {len(keys)} entries")
        except redis.RedisError as e:
            logger.warning(f"Redis clear failed: {e}")

    def get_stats(self) -> dict:
        """
        Get cache statistics

        Returns:
            Dictionary with cache stats
        """
        if not self.redis:
            return {
                "backend": "redis",
                "status": "disconnected",
                "error": "Redis connection failed"
            }

        try:
            keys = self.redis.keys("kiosk:*")
            info = self.redis.info('stats')

            # Get TTLs for first 20 keys as samples
            sample_entries = []
            for key in keys[:20]:
                ttl = self.redis.ttl(key)
                sample_entries.append({
                    "key": key.replace("kiosk:", ""),
                    "ttl_seconds": ttl if ttl > 0 else "expired"
                })

            return {
                "backend": "redis",
                "status": "connected",
                "total_entries": len(keys),
                "default_ttl_seconds": self.default_ttl,
                "redis_version": self.redis.info()['redis_version'],
                "total_connections": info.get('total_connections_received', 'N/A'),
                "total_commands": info.get('total_commands_processed', 'N/A'),
                "sample_entries": sample_entries,
                "all_keys": [k.replace("kiosk:", "") for k in keys]
            }
        except redis.RedisError as e:
            logger.warning(f"Redis stats failed: {e}")
            return {
                "backend": "redis",
                "status": "error",
                "error": str(e)
            }

    @staticmethod
    def _json_serializer(obj):
        """
        Custom JSON serializer for objects not serializable by default

        Handles: datetime, date, Pydantic models (v1 and v2)
        """
        if isinstance(obj, (datetime, date)):
            return obj.isoformat()
        # Pydantic v2 uses model_dump(), v1 uses dict()
        if hasattr(obj, 'model_dump'):  # Pydantic v2
            return obj.model_dump()
        if hasattr(obj, 'dict'):  # Pydantic v1
            return obj.dict()
        if hasattr(obj, '__dict__'):  # Other objects
            return obj.__dict__
        raise TypeError(f"Object of type {type(obj)} is not JSON serializable")
