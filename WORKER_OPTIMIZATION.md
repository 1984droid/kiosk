# Worker Optimization for Kiosk Caching

## Current Issue

You have **24 workers** but **in-memory cache doesn't share between workers**!

```
Worker 1: Has its own cache
Worker 2: Has its own cache
...
Worker 24: Has its own cache

Result: 24 separate caches = poor hit rate! 😢
```

## Quick Fix (Recommended Now)

### Reduce to 4 Workers

Edit `.env`:
```env
WORKERS=4
```

Restart:
```powershell
python restart_network_server.bat
```

**Why 4?**
- ✅ Still has concurrency (handles 4 requests simultaneously)
- ✅ Better cache hit rate (25% vs 4%)
- ✅ Plenty for kiosk use case (not high traffic)
- ✅ No code changes needed

---

## Long-term Solution: Redis

### Install Redis

**Option A: Windows Native**
1. Download: https://github.com/microsoftarchive/redis/releases
2. Extract to `C:\Redis`
3. Run: `C:\Redis\redis-server.exe`

**Option B: WSL (Recommended)**
```bash
wsl
sudo apt update
sudo apt install redis-server
sudo service redis-server start
```

### Update Dependencies

Add to `requirements.txt`:
```
redis==5.0.1
```

Install:
```powershell
pip install redis
```

### Create Redis Cache Service

Create `app/services/redis_cache_service.py`:
```python
import redis
import json
import logging
from typing import Any, Optional
from datetime import datetime

logger = logging.getLogger(__name__)


class RedisCacheService:
    """Redis-based cache service for multi-worker deployments"""

    def __init__(self, host: str = 'localhost', port: int = 6379, default_ttl: int = 60):
        self.redis = redis.Redis(
            host=host,
            port=port,
            decode_responses=True,
            socket_connect_timeout=2,
            socket_timeout=2
        )
        self.default_ttl = default_ttl
        logger.info(f"RedisCacheService initialized (host={host}, port={port}, ttl={default_ttl}s)")

    def get(self, key: str, ttl_seconds: Optional[int] = None) -> Optional[Any]:
        """Get cached data"""
        try:
            data = self.redis.get(f"kiosk:{key}")
            if data:
                logger.debug(f"Cache HIT: {key}")
                return json.loads(data)
            logger.debug(f"Cache MISS: {key}")
            return None
        except Exception as e:
            logger.warning(f"Redis get failed: {e}")
            return None

    def set(self, key: str, data: Any, ttl_seconds: Optional[int] = None) -> None:
        """Store data in cache"""
        try:
            ttl = ttl_seconds if ttl_seconds is not None else self.default_ttl
            self.redis.setex(
                f"kiosk:{key}",
                ttl,
                json.dumps(data, default=str)  # default=str handles datetime
            )
            logger.debug(f"Cache SET: {key} (ttl={ttl}s)")
        except Exception as e:
            logger.warning(f"Redis set failed: {e}")

    def invalidate(self, key: str) -> None:
        """Invalidate a specific cache entry"""
        try:
            self.redis.delete(f"kiosk:{key}")
            logger.debug(f"Cache INVALIDATE: {key}")
        except Exception as e:
            logger.warning(f"Redis delete failed: {e}")

    def invalidate_pattern(self, pattern: str) -> None:
        """Invalidate all keys matching pattern"""
        try:
            keys = self.redis.keys(f"kiosk:*{pattern}*")
            if keys:
                self.redis.delete(*keys)
                logger.debug(f"Cache INVALIDATE_PATTERN: {pattern} ({len(keys)} keys)")
        except Exception as e:
            logger.warning(f"Redis pattern delete failed: {e}")

    def clear(self) -> None:
        """Clear all kiosk cache entries"""
        try:
            keys = self.redis.keys("kiosk:*")
            if keys:
                self.redis.delete(*keys)
                logger.info(f"Cache CLEARED: {len(keys)} entries")
        except Exception as e:
            logger.warning(f"Redis clear failed: {e}")

    def get_stats(self) -> dict:
        """Get cache statistics"""
        try:
            keys = self.redis.keys("kiosk:*")
            return {
                "total_entries": len(keys),
                "default_ttl_seconds": self.default_ttl,
                "backend": "redis",
                "keys": [k.replace("kiosk:", "") for k in keys[:50]]  # First 50
            }
        except Exception as e:
            logger.warning(f"Redis stats failed: {e}")
            return {"error": str(e)}
```

### Update deps.py

```python
from app.services.redis_cache_service import RedisCacheService

@lru_cache
def get_kiosk_cache_service() -> RedisCacheService:
    """Singleton Redis cache service - shared across all workers!"""
    return RedisCacheService(default_ttl_seconds=60)
```

### Restart with 24 Workers

Now you can use all 24 workers with shared Redis cache:

```env
WORKERS=24
```

---

## Performance Comparison

### In-Memory (24 workers):
- Cache hit rate: **~4%** (1 in 24)
- Each worker has own cache
- No sharing

### In-Memory (4 workers):
- Cache hit rate: **~25%** (1 in 4)
- Still separate caches
- Good enough for kiosks

### Redis (24 workers):
- Cache hit rate: **~95%** (shared cache)
- All workers share cache
- Survives restarts
- Can distribute across servers

---

## Decision Matrix

| Solution | Cache Hit Rate | Setup Effort | Best For |
|----------|---------------|--------------|----------|
| 24 workers (current) | 4% | None | ❌ Not recommended |
| **4 workers** | **25%** | **5 minutes** | **✅ Quick fix** |
| 1 worker | 100% | 5 minutes | Small deployments |
| Redis + 24 workers | 95% | 1 hour | Production scale |

---

## Recommendation

### Now (5 minutes):
```env
WORKERS=4
```

### Later (1 hour):
Install Redis + update cache service

### Why This Approach?
- ✅ Quick win now (5 min)
- ✅ Proper solution later (1 hour)
- ✅ No downtime switching between them

---

## Testing

### Check Worker Count

```bash
# Linux/WSL
ps aux | grep uvicorn

# Windows
tasklist | findstr python
```

You should see 4 Python processes (1 master + 4 workers if WORKERS=4).

### Check Cache Performance

```bash
# Make requests and check logs
tail -f logs/app.log | grep "Cache"

# Should see:
# Cache MISS: shop_floor:branch:140
# Cache HIT: shop_floor:branch:140
# Cache HIT: shop_floor:branch:140
```

With 4 workers, you'll see more HITs than with 24.

---

## Summary

🔴 **Current:** 24 workers + in-memory cache = **poor performance**
🟡 **Quick fix:** 4 workers + in-memory cache = **good performance**
🟢 **Best:** 24 workers + Redis cache = **excellent performance**

**Action:** Change `WORKERS=4` in `.env` now, add Redis later!
