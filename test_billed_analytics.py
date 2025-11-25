#!/usr/bin/env python3
"""Quick test script for billed analytics endpoint"""
import sys
from datetime import date

# Add project to path
sys.path.insert(0, '.')

from app.infrastructure.excede_client import ExcedeGateway
from app.services.billed_analytics_service import BilledAnalyticsService
from app.schemas.billed_analytics import BilledAnalyticsRequest
from excede_sdk.config import Settings as ExcedeSettings
from excede_sdk.client import ExcedeClient as SdkExcedeClient

def test_service():
    """Test the analytics service directly"""
    print("Testing Billed Analytics Service...")
    print("=" * 60)

    # Get gateway (mimic deps.py pattern)
    settings = ExcedeSettings()
    sdk = SdkExcedeClient(settings=settings)
    gateway = ExcedeGateway(sdk)
    service = BilledAnalyticsService(gateway)

    # Test request
    request = BilledAnalyticsRequest(
        branch_id="120",
        date_end=None,  # Today
        weeks_back=4,   # Last 4 weeks for quick test
        include_estimates=False
    )

    print(f"\nFetching analytics for branch {request.branch_id}")
    print(f"Weeks back: {request.weeks_back}")

    try:
        result = service.generate_analytics(request)

        print("\n[SUCCESS]")
        print("\nCurrent Week:")
        print(f"  Period: {result.current_week.period_label}")
        print(f"  Total Profit: ${result.current_week.breakdown.total_profit:,.2f}")
        print(f"  Total Revenue: ${result.current_week.breakdown.total_revenue:,.2f}")
        print(f"  Total Cost: ${result.current_week.breakdown.total_cost:,.2f}")
        print(f"  Service Orders: {result.current_week.breakdown.service_order_count}")

        print("\nProfit Breakdown:")
        print(f"  Labor: ${result.current_week.breakdown.labor_profit:,.2f}")
        print(f"  Parts: ${result.current_week.breakdown.parts_profit:,.2f}")
        print(f"  Sublet: ${result.current_week.breakdown.sublet_profit:,.2f}")
        print(f"  Misc: ${result.current_week.breakdown.misc_profit:,.2f}")
        print(f"  Supplies: ${result.current_week.breakdown.supplies_profit:,.2f}")
        print(f"  Diagnostic: ${result.current_week.breakdown.diagnostic_profit:,.2f}")

        if result.goal_amount:
            print(f"\nGoal: ${result.goal_amount:,.2f}")
            percentage = (result.current_week.breakdown.total_profit / result.goal_amount) * 100
            print(f"Progress: {percentage:.1f}%")

        print("\n" + "=" * 60)
        print("[OK] Service is working correctly!")

    except Exception as e:
        print(f"\n[ERROR]: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    test_service()
