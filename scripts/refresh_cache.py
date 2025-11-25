"""
Cache Refresh Script

Manually refresh all Redis cache entries for shop floor and billed analytics dashboards.
Useful for forcing an immediate cache update without waiting for the scheduled refresher service.
"""
import asyncio
import logging
import sys
from datetime import datetime
from pathlib import Path

# Add parent directory to path to import app modules
sys.path.insert(0, str(Path(__file__).parent.parent))

from dotenv import load_dotenv
from excede_sdk.config import Settings as ExcedeSettings
from excede_sdk.client import ExcedeClient as SdkExcedeClient
from app.infrastructure.excede_client import ExcedeGateway
from app.services.kiosk_service import KioskService
from app.services.kiosk_config_service import KioskConfigService
from app.services.redis_cache_service import RedisCacheService
from app.services.billed_analytics_service import BilledAnalyticsService
from app.schemas.billed_analytics import BilledAnalyticsRequest

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)

# Configuration
BRANCHES = ['120', '130', '140', '170', '190', '199']


def initialize_services():
    """Initialize ExcedeClient, KioskService, BilledAnalyticsService, and RedisCacheService"""
    logger.info("Initializing services...")

    # Initialize Excede SDK
    excede_settings = ExcedeSettings()
    excede_sdk = SdkExcedeClient(settings=excede_settings)
    excede_gateway = ExcedeGateway(excede_sdk)

    # Initialize kiosk config
    kiosk_config = KioskConfigService()

    # Initialize services
    kiosk_service = KioskService(excede_gateway, kiosk_config)
    billed_analytics_service = BilledAnalyticsService(excede_gateway)

    # Initialize Redis cache
    redis_cache = RedisCacheService(
        host='localhost',
        port=6969,
        db=0,
        default_ttl=86400  # 24 hours
    )

    logger.info("Services initialized successfully")
    return kiosk_service, billed_analytics_service, redis_cache


async def refresh_branch_cache(
    branch_id: str,
    kiosk_service: KioskService,
    billed_analytics_service: BilledAnalyticsService,
    redis_cache: RedisCacheService
):
    """Refresh cache for a single branch"""
    logger.info(f"[{branch_id}] Starting cache refresh...")
    start_time = datetime.now()

    success_count = 0
    total_count = 2

    # 1. Shop Floor Dashboard
    try:
        dashboard = kiosk_service.get_shop_floor_dashboard(branch_id=branch_id)
        cache_key = f"shop_floor:branch:{branch_id}"
        redis_cache.set(cache_key, dashboard, ttl_seconds=86400)
        logger.info(f"[{branch_id}] SUCCESS: Shop floor dashboard cached")
        success_count += 1
    except Exception as e:
        logger.error(f"[{branch_id}] FAILED: Shop floor - {e}")

    # 2. Billed Analytics
    try:
        request = BilledAnalyticsRequest(
            branch_id=branch_id,
            date_end=None,
            weeks_back=13,
            include_estimates=False
        )
        analytics = billed_analytics_service.generate_analytics(request)
        cache_key = f"billed_analytics:branch:{branch_id}"
        redis_cache.set(cache_key, analytics, ttl_seconds=86400)
        logger.info(f"[{branch_id}] SUCCESS: Billed analytics cached")
        success_count += 1
    except Exception as e:
        logger.error(f"[{branch_id}] FAILED: Billed analytics failed: {e}")

    elapsed = (datetime.now() - start_time).total_seconds()
    logger.info(f"[{branch_id}] Completed {success_count}/{total_count} caches in {elapsed:.1f}s")
    return success_count == total_count


async def refresh_all_caches(branches: list = None):
    """Refresh cache for all branches"""
    branches = branches or BRANCHES

    logger.info("=" * 80)
    logger.info("CACHE REFRESH SCRIPT")
    logger.info("=" * 80)
    logger.info(f"Branches to refresh: {branches}")
    logger.info(f"Redis: localhost:6969")
    logger.info("=" * 80)
    logger.info("")

    # Initialize services
    kiosk_service, billed_analytics_service, redis_cache = initialize_services()
    logger.info("")

    # Test Redis connection
    try:
        # Test by trying to get a non-existent key
        redis_cache.get("test_connection_key")
        logger.info("Redis connection successful")
    except Exception as e:
        logger.error(f"Redis connection failed: {e}")
        logger.error("Make sure Redis is running on localhost:6969")
        return False

    logger.info("")
    logger.info("Starting cache refresh...")
    logger.info("")

    # Refresh each branch
    total_start = datetime.now()
    success_count = 0

    for i, branch_id in enumerate(branches, 1):
        logger.info(f"--- Branch {i}/{len(branches)} ---")
        success = await refresh_branch_cache(
            branch_id,
            kiosk_service,
            billed_analytics_service,
            redis_cache
        )
        if success:
            success_count += 1
        logger.info("")

        # Small delay between branches
        if i < len(branches):
            await asyncio.sleep(1)

    total_elapsed = (datetime.now() - total_start).total_seconds()

    # Summary
    logger.info("=" * 80)
    logger.info("CACHE REFRESH COMPLETE")
    logger.info("=" * 80)
    logger.info(f"Branches refreshed: {success_count}/{len(branches)}")
    logger.info(f"Total time: {total_elapsed:.1f}s")
    logger.info(f"Average time per branch: {total_elapsed/len(branches):.1f}s")
    logger.info("=" * 80)

    return success_count == len(branches)


async def main():
    """Main entry point"""
    import argparse

    parser = argparse.ArgumentParser(description='Refresh Redis cache for shop floor and billed analytics dashboards')
    parser.add_argument(
        '--branches',
        nargs='+',
        default=None,
        help='Specific branch IDs to refresh (default: all branches)'
    )

    args = parser.parse_args()

    try:
        success = await refresh_all_caches(branches=args.branches)
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        logger.info("\nCache refresh interrupted by user")
        sys.exit(130)
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
