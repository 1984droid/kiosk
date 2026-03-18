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
from app.services.billed_analytics_service import BilledAnalyticsService
from app.schemas.billed_analytics import BilledAnalyticsRequest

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
REFRESH_INTERVAL = 300  # 5 minutes (wait 5 minutes after completion before next cycle)
STAGGER_DELAY = 2  # seconds between branch requests


def initialize_services():
    """Initialize ExcedeClient, KioskService, BilledAnalyticsService, and RedisCacheService"""
    logger.info("Initializing services...")

    # Initialize Excede SDK (loads from .env automatically)
    excede_settings = ExcedeSettings()
    excede_sdk = SdkExcedeClient(settings=excede_settings)
    excede_gateway = ExcedeGateway(excede_sdk)

    # Initialize kiosk config
    kiosk_config = KioskConfigService()

    # Initialize kiosk service
    kiosk_service = KioskService(excede_gateway, kiosk_config)

    # Initialize billed analytics service
    billed_analytics_service = BilledAnalyticsService(excede_gateway)

    # Initialize Redis cache
    redis_cache = RedisCacheService(
        host='localhost',
        port=6969,
        db=0,
        default_ttl=86400  # 24 hours (effectively no expiration - refresher keeps it fresh)
    )

    logger.info("Services initialized successfully")
    return kiosk_service, billed_analytics_service, redis_cache


async def refresh_branch_data(
    branch_id: str,
    kiosk_service: KioskService,
    billed_analytics_service: BilledAnalyticsService,
    redis_cache: RedisCacheService
):
    """Refresh all dashboard data for a single branch"""
    try:
        # 1. Shop Floor Dashboard
        logger.info(f"[{branch_id}] Fetching shop floor dashboard...")
        start_time = datetime.now()

        dashboard = kiosk_service.get_shop_floor_dashboard(branch_id=branch_id)
        cache_key = f"shop_floor:branch:{branch_id}"
        redis_cache.set(cache_key, dashboard.model_dump(), ttl_seconds=86400)

        elapsed = (datetime.now() - start_time).total_seconds()
        logger.info(f"[{branch_id}] SUCCESS: Cached shop floor dashboard ({elapsed:.1f}s)")

    except Exception as e:
        logger.error(f"[{branch_id}] FAILED shop floor: {e}", exc_info=True)

    try:
        # 2. Billed Analytics (13 weeks)
        logger.info(f"[{branch_id}] Fetching billed analytics...")
        start_time = datetime.now()

        request = BilledAnalyticsRequest(
            branch_id=branch_id,
            date_end=None,  # defaults to today
            weeks_back=13,
            include_estimates=False
        )
        analytics = billed_analytics_service.generate_analytics(request)

        cache_key = f"billed_analytics:branch:{branch_id}"
        redis_cache.set(cache_key, analytics.model_dump(), ttl_seconds=86400)

        elapsed = (datetime.now() - start_time).total_seconds()
        logger.info(f"[{branch_id}] SUCCESS: Cached billed analytics ({elapsed:.1f}s)")

    except Exception as e:
        logger.error(f"[{branch_id}] FAILED billed analytics: {e}", exc_info=True)


async def refresh_all_branches(
    kiosk_service: KioskService,
    billed_analytics_service: BilledAnalyticsService,
    redis_cache: RedisCacheService
):
    """Refresh data for all branches with staggered delays"""
    logger.info(f"Starting refresh cycle for {len(BRANCHES)} branches")

    for branch_id in BRANCHES:
        await refresh_branch_data(branch_id, kiosk_service, billed_analytics_service, redis_cache)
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
    logger.info("Caching: Shop Floor Dashboards + Billed Analytics")
    logger.info("=" * 80)

    # Initialize services
    kiosk_service, billed_analytics_service, redis_cache = initialize_services()
    logger.info("")

    cycle_count = 0
    while True:
        cycle_count += 1
        cycle_start = datetime.now()
        logger.info("=" * 80)
        logger.info(f"CYCLE {cycle_count} - {cycle_start.strftime('%Y-%m-%d %H:%M:%S')}")
        logger.info("=" * 80)

        try:
            await refresh_all_branches(kiosk_service, billed_analytics_service, redis_cache)
        except Exception as e:
            logger.error(f"Error in refresh cycle: {e}", exc_info=True)

        cycle_duration = (datetime.now() - cycle_start).total_seconds()
        logger.info(f"Cycle completed in {cycle_duration:.1f} seconds")
        logger.info(f"Sleeping for {REFRESH_INTERVAL} seconds before next cycle...")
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
