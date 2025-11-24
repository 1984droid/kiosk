"""
Standalone data refresher service for kiosk displays

This service runs independently and continuously updates Redis cache with fresh data
for all branches. The kiosk API endpoints just read from Redis, ensuring:
- Instant responses (no computation on request)
- No cache mismatches (data is always complete when written)
- Reliable 24/7 operation for shop floor displays

Run this service separately from the main API:
    python data_refresher_service.py
"""
import logging
import time
from datetime import datetime

from excede_sdk.client import ExcedeClient as SdkExcedeClient
from excede_sdk.config import Settings as ExcedeSettings
from app.infrastructure.excede_client import ExcedeGateway
from app.services.kiosk_service import KioskService
from app.services.kiosk_config_service import KioskConfigService
from app.services.redis_cache_service import RedisCacheService

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Branches to keep updated (exclude corporate branches)
ACTIVE_BRANCHES = ['120', '130', '140', '170', '190', '199']

# Refresh interval in seconds (4 minutes to keep kiosk data fresh)
REFRESH_INTERVAL = 240


def initialize_services():
    """Initialize all required services"""
    logger.info("Initializing services...")

    # Initialize Excede SDK client (picks up settings from .env)
    excede_settings = ExcedeSettings()
    sdk_client = SdkExcedeClient(settings=excede_settings)
    
    # Wrap SDK client in gateway
    excede_gateway = ExcedeGateway(sdk_client)

    # Initialize config service
    config_service = KioskConfigService()

    # Initialize Redis cache
    redis_cache = RedisCacheService(
        host='localhost',
        port=6969,
        db=0,
        default_ttl=86400  # 24 hours (effectively no expiration - refresher keeps it fresh)
    )

    # Initialize kiosk service with gateway
    kiosk_service = KioskService(excede_gateway, config_service)

    logger.info("✅ Services initialized")
    return kiosk_service, redis_cache


def refresh_branch_data(kiosk_service: KioskService, redis_cache: RedisCacheService, branch_id: str):
    """Refresh data for a single branch"""
    try:
        logger.info(f"[{branch_id}] Fetching shop floor dashboard...")
        start_time = time.time()

        # Fetch fresh data from Excede
        dashboard = kiosk_service.get_shop_floor_dashboard(branch_id)

        # Store in Redis with same key format as CachedKioskService
        cache_key = f"shop_floor:branch:{branch_id}"
        redis_cache.set(cache_key, dashboard, ttl_seconds=86400)  # 24 hours (no expiration - refresher keeps it fresh)

        elapsed = time.time() - start_time
        logger.info(f"[{branch_id}] ✅ Cached shop floor dashboard ({elapsed:.1f}s)")

    except Exception as e:
        logger.error(f"[{branch_id}] ❌ Failed to refresh data: {e}", exc_info=True)


def refresh_all_branches(kiosk_service: KioskService, redis_cache: RedisCacheService, branches: list[str]):
    """Refresh data for all branches"""
    logger.info(f"Starting refresh cycle for {len(branches)} branches")
    cycle_start = time.time()

    for branch_id in branches:
        refresh_branch_data(kiosk_service, redis_cache, branch_id)

        # Small delay between branches to avoid overwhelming the API
        time.sleep(2)

    cycle_elapsed = time.time() - cycle_start
    logger.info(f"✅ Refresh cycle completed in {cycle_elapsed:.1f}s")


def main():
    """Main service loop"""
    logger.info("=" * 80)
    logger.info("KIOSK DATA REFRESHER SERVICE")
    logger.info("=" * 80)
    logger.info(f"Branches: {ACTIVE_BRANCHES}")
    logger.info(f"Refresh interval: {REFRESH_INTERVAL} seconds")
    logger.info("=" * 80)

    # Initialize services
    kiosk_service, redis_cache = initialize_services()

    cycle = 0

    try:
        while True:
            cycle += 1
            logger.info("")
            logger.info(f"{'=' * 80}")
            logger.info(f"CYCLE {cycle} - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            logger.info(f"{'=' * 80}")

            # Refresh all branches
            refresh_all_branches(kiosk_service, redis_cache, ACTIVE_BRANCHES)

            # Wait until next cycle
            logger.info(f"Sleeping for {REFRESH_INTERVAL} seconds until next cycle...")
            time.sleep(REFRESH_INTERVAL)

    except KeyboardInterrupt:
        logger.info("")
        logger.info("=" * 80)
        logger.info("Shutting down data refresher service...")
        logger.info("=" * 80)
    except Exception as e:
        logger.error(f"Fatal error in main loop: {e}", exc_info=True)
        raise


if __name__ == "__main__":
    main()
