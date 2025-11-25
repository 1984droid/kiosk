"""
Test Excede API connection and data retrieval
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from excede_sdk.client import ExcedeClient
from excede_sdk.config import Settings
from excede_sdk.excede_api_client.models import DbSearchCriteria

def main():
    print("=== Testing Excede API Connection ===\n")

    # Load settings
    settings = Settings()
    print(f"Base URL: {settings.base_url}")
    print(f"Client ID: {settings.client_id}")
    print(f"Branch ID: {settings.branch_id}")
    print()

    # Create client
    try:
        client = ExcedeClient(settings)
        print("✅ ExcedeClient created successfully")
    except Exception as e:
        print(f"❌ Failed to create ExcedeClient: {e}")
        return

    # Test 1: Get token
    try:
        token = client.get_token()
        print(f"✅ Token retrieved: {token[:20]}...")
    except Exception as e:
        print(f"❌ Failed to get token: {e}")
        return

    print()
    print("=== Test 1: Query with NO filters (WHERE='') ===")
    try:
        criteria = DbSearchCriteria(
            where="",
            limit=5,
        )
        result = client.dispatch(
            "excede_sdk.excede_api_client.api.service_order.post_api_search_service_order_header",
            body=criteria,
        )

        if hasattr(result, 'items'):
            items = result.items
        elif isinstance(result, dict):
            items = result.get('items', [])
        else:
            items = []

        print(f"   Found {len(items)} service orders")
        if items:
            print(f"   Sample IDs: {[item.id if hasattr(item, 'id') else item.get('Id') for item in items[:3]]}")
        else:
            print("   ⚠️  No service orders returned (database might be empty)")

    except Exception as e:
        print(f"   ❌ Error: {e}")

    print()
    print("=== Test 2: Query with Estimate eq 0 and Posted eq 0 (open orders) ===")
    try:
        criteria = DbSearchCriteria(
            where="Estimate eq 0 and Posted eq 0",
            limit=5,
        )
        result = client.dispatch(
            "excede_sdk.excede_api_client.api.service_order.post_api_search_service_order_header",
            body=criteria,
        )

        if hasattr(result, 'items'):
            items = result.items
        elif isinstance(result, dict):
            items = result.get('items', [])
        else:
            items = []

        print(f"   Found {len(items)} open service orders")
        if items:
            sample = items[0]
            if hasattr(sample, 'to_dict'):
                sample_dict = sample.to_dict()
            elif isinstance(sample, dict):
                sample_dict = sample
            else:
                sample_dict = {}

            print(f"   Sample order fields:")
            for key in ['Id', 'BrnId', 'Posted', 'Estimate', 'Status', 'CusName', 'DateCreate']:
                val = sample_dict.get(key, 'N/A')
                print(f"     {key}: {val}")

    except Exception as e:
        print(f"   ❌ Error: {e}")

    print()
    print("=== Test 3: Query with Posted eq 0 and Estimate eq 0 ===")
    try:
        criteria = DbSearchCriteria(
            where="Posted eq 0 and Estimate eq 0",
            limit=5,
        )
        result = client.dispatch(
            "excede_sdk.excede_api_client.api.service_order.post_api_search_service_order_header",
            body=criteria,
        )

        if hasattr(result, 'items'):
            items = result.items
        elif isinstance(result, dict):
            items = result.get('items', [])
        else:
            items = []

        print(f"   Found {len(items)} open non-estimate service orders")

    except Exception as e:
        print(f"   ❌ Error: {e}")

    print()
    print("=== Recommendations ===")
    print("If all queries return 0 results:")
    print("  1. Check if there's actual data in the Excede system")
    print("  2. Verify the branch ID has access to service orders")
    print("  3. Try removing filters (use WHERE='')")
    print("  4. Check Excede API permissions for your credentials")

if __name__ == "__main__":
    main()
