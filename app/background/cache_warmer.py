# app/background/cache_warmer.py
"""
Background cache warmer to keep branch data fresh in Redis

Runs continuously to prefetch all branch data before it's requested,
ensuring instant responses for all kiosk displays.
"""
import asyncio
import logging
from datetime import datetime
from typing import List

from app.deps import get_excede_gateway, get_kiosk_config_service, get_kiosk_cache_service, get_kiosk_service, get_cached_kiosk_service

logger = logging.getLogger(__name__)


# DISABLED - This cache warmer caused backend crashes due to dependency injection issues
# The system now relies on Redis caching (5-min TTL) + client-side prefetching instead

# async def warm_branch_cache(branches: List[str], interval_seconds: int = 240):
#     """
#     Continuously warm the cache for specified branches
#
#     Args:
#         branches: List of branch IDs to keep warm
#         interval_seconds: How often to refresh (default 240 = 4 minutes, before 5-min expiry)
#     """
#     logger.info(f"Starting cache warmer for branches: {branches}")
#     logger.info(f"Refresh interval: {interval_seconds} seconds")
#
#     # Initialize dependencies
#     gateway = get_excede_gateway()
#     config = get_kiosk_config_service()
#     cache = get_kiosk_cache_service()
#     kiosk_service = get_kiosk_service(gateway, config)
#     cached_service = get_cached_kiosk_service(kiosk_service, cache)
#
#     cycle = 0
#     while True:
#         cycle += 1
#         start_time = datetime.now()
#         logger.info(f"[Cycle {cycle}] Starting cache refresh for {len(branches)} branches")
#
#         for branch_id in branches:
#             try:
#                 logger.info(f"[Cycle {cycle}] Warming cache for branch {branch_id}")
#                 # This will cache the data in Redis for 5 minutes
#                 cached_service.get_shop_floor_dashboard(branch_id)
#                 logger.info(f"[Cycle {cycle}] ✓ Branch {branch_id} cached")
#
#                 # Small delay between branches to avoid overwhelming the API
#                 await asyncio.sleep(2)
#
#             except Exception as e:
#                 logger.error(f"[Cycle {cycle}] ✗ Failed to warm cache for branch {branch_id}: {e}")
#
#         elapsed = (datetime.now() - start_time).total_seconds()
#         logger.info(f"[Cycle {cycle}] Completed in {elapsed:.1f}s. Next refresh in {interval_seconds}s")
#
#         # Wait until next cycle
#         await asyncio.sleep(interval_seconds)
#
#
# def start_cache_warmer(branches: List[str], interval_seconds: int = 240):
#     """
#     Start the cache warmer as a background task
#
#     Call this from main.py on startup
#     """
#     asyncio.create_task(warm_branch_cache(branches, interval_seconds))
#     logger.info("Cache warmer task created")
