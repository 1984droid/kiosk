#!/usr/bin/env python3
"""
Test script for Redis connection and kiosk cache service
"""
import sys
from app.services.redis_cache_service import RedisCacheService


def test_redis_connection():
    """Test Redis connection and basic operations"""
    print("=" * 60)
    print("Redis Connection Test")
    print("=" * 60)

    # Create cache service
    print("\n1. Connecting to Redis...")
    cache = RedisCacheService(
        host='localhost',
        port=6969,  # Your Redis is configured on port 6969
        db=0,
        default_ttl=60
    )

    if not cache.redis:
        print("[FAIL] FAILED: Could not connect to Redis")
        print("\nMake sure Redis is running:")
        print("  Windows: Start redis-server.exe")
        print("  WSL: sudo service redis-server start")
        return False

    print("[OK] Connected to Redis successfully!")

    # Test set
    print("\n2. Testing cache SET...")
    test_data = {
        "test": "value",
        "number": 42,
        "nested": {"key": "data"}
    }
    cache.set("test_key", test_data, ttl_seconds=300)
    print("[OK] Data cached successfully")

    # Test get
    print("\n3. Testing cache GET...")
    retrieved = cache.get("test_key")
    if retrieved == test_data:
        print("[OK] Data retrieved successfully!")
        print(f"   Retrieved: {retrieved}")
    else:
        print("[FAIL] FAILED: Retrieved data doesn't match")
        return False

    # Test stats
    print("\n4. Getting cache stats...")
    stats = cache.get_stats()
    print(f"[OK] Cache stats:")
    print(f"   Backend: {stats.get('backend')}")
    print(f"   Status: {stats.get('status')}")
    print(f"   Total entries: {stats.get('total_entries')}")
    print(f"   Redis version: {stats.get('redis_version')}")

    # Test invalidate
    print("\n5. Testing cache INVALIDATE...")
    cache.invalidate("test_key")
    retrieved = cache.get("test_key")
    if retrieved is None:
        print("[OK] Cache invalidation successful")
    else:
        print("[FAIL] FAILED: Key still exists after invalidation")
        return False

    # Test pattern invalidation
    print("\n6. Testing pattern invalidation...")
    cache.set("branch:140:data", {"branch": 140}, ttl_seconds=300)
    cache.set("branch:170:data", {"branch": 170}, ttl_seconds=300)
    cache.set("other:data", {"other": True}, ttl_seconds=300)

    cache.invalidate_pattern("branch:140")
    if cache.get("branch:140:data") is None and cache.get("other:data") is not None:
        print("[OK] Pattern invalidation successful")
    else:
        print("[FAIL] FAILED: Pattern invalidation not working correctly")
        return False

    # Cleanup
    print("\n7. Cleaning up test data...")
    cache.clear()
    print("[OK] Cleanup complete")

    print("\n" + "=" * 60)
    print("[OK] ALL TESTS PASSED!")
    print("=" * 60)
    print("\nRedis is ready for kiosk caching!")
    print("\nNext steps:")
    print("  1. Restart backend: python restart_network_server.bat")
    print("  2. Check logs for: '[OK] RedisCacheService connected'")
    print("  3. Test kiosk: http://192.168.12.196:8000/api/v1/kiosk/shop-floor")
    print("  4. View cache stats: http://192.168.12.196:8000/api/v1/kiosk/cache/stats")
    print()

    return True


if __name__ == "__main__":
    try:
        success = test_redis_connection()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n[FAIL] UNEXPECTED ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
