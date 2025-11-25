"""
Kiosk Data Refresher Service

Background service that continuously refreshes kiosk dashboard data in Redis cache.
Runs independently from the API server to keep cache warm.
"""
import asyncio
import logging
import sys
from datetime import datetime
from typing import List
import os
from dotenv import load_dotenv

from excede_sdk.config import Settings as ExcedeSettings
from excede_sdk.client import ExcedeClient as SdkExcedeClient
from app.infrastructure.excede_client import ExcedeGateway
from app.services.kiosk_service import KioskService
from app.services.kiosk_config_service import KioskConfigService
from app.services.redis_cache_service import RedisCacheService

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/data_refresher_stderr.log', encoding='utf-8'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

# Configuration
BRANCHES = ['120', '130', '140', '170', '190', '199']
REFRESH_INTERVAL = 240  # 4 minutes (matches kiosk 5-minute refresh with buffer)
STAGGER_DELAY = 2  # seconds between branch requests


def initialize_services():
    """Initialize ExcedeClient, KioskService, and RedisCacheService"""
    logger.info("Initializing services...")

    # Initialize Excede SDK (loads from .env automatically)
    excede_settings = ExcedeSettings()
    excede_sdk = SdkExcedeClient(settings=excede_settings)
    excede_gateway = ExcedeGateway(excede_sdk)

    # Initialize kiosk config
    kiosk_config = KioskConfigService()

    # Initialize kiosk service
    kiosk_service = KioskService(excede_gateway, kiosk_config)

    # Initialize Redis cache
    redis_cache = RedisCacheService(
        host='localhost',
        port=6969,
        db=0,
        default_ttl=86400  # 24 hours (effectively no expiration - refresher keeps it fresh)
    )

    logger.info("Services initialized successfully")
    return kiosk_service, redis_cache


async def refresh_branch_data(
    branch_id: str,
    kiosk_service: KioskService,
    redis_cache: RedisCacheService
):
    """Refresh all dashboard data for a single branch"""
    try:
        logger.info(f"[{branch_id}] Fetching shop floor dashboard...")
        start_time = datetime.now()

        # Fetch dashboard data
        dashboard = kiosk_service.get_shop_floor_dashboard(branch_id=branch_id)

        # Cache with 24-hour TTL (refresher keeps it fresh)
        cache_key = f"shop_floor:branch:{branch_id}"
        redis_cache.set(cache_key, dashboard, ttl_seconds=86400)

        elapsed = (datetime.now() - start_time).total_seconds()
        logger.info(f"[{branch_id}] SUCCESS: Cached shop floor dashboard ({elapsed:.1f}s)")

    except Exception as e:
        logger.error(f"[{branch_id}] FAILED: {e}", exc_info=True)


async def refresh_all_branches(
    kiosk_service: KioskService,
    redis_cache: RedisCacheService
):
    """Refresh data for all branches with staggered delays"""
    logger.info(f"Starting refresh cycle for {len(BRANCHES)} branches")

    for branch_id in BRANCHES:
        await refresh_branch_data(branch_id, kiosk_service, redis_cache)
        # Stagger requests to avoid overwhelming the API
        await asyncio.sleep(STAGGER_DELAY)

    logger.info("Refresh cycle completed successfully")


async def main():
    """Main service loop"""
    logger.info("=" * 80)
    logger.info("KIOSK DATA REFRESHER SERVICE")
    logger.info("=" * 80)
    logger.info(f"Branches: {BRANCHES}")
    logger.info(f"Refresh interval: {REFRESH_INTERVAL} seconds")
    logger.info("=" * 80)

    # Initialize services
    kiosk_service, redis_cache = initialize_services()
    logger.info("")

    cycle_count = 0
    while True:
        cycle_count += 1
        logger.info("=" * 80)
        logger.info(f"CYCLE {cycle_count} - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        logger.info("=" * 80)

        try:
            await refresh_all_branches(kiosk_service, redis_cache)
        except Exception as e:
            logger.error(f"❌ Error in refresh cycle: {e}", exc_info=True)

        logger.info(f"Sleeping for {REFRESH_INTERVAL} seconds...")
        logger.info("")
        await asyncio.sleep(REFRESH_INTERVAL)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Service stopped by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)
