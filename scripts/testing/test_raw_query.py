"""
Minimal test - just query Excede directly
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from excede_sdk.client import ExcedeClient
from excede_sdk.config import Settings
from excede_sdk.excede_api_client.models import DbSearchCriteria

def main():
    print("=== Direct Excede Query Test ===\n")

    settings = Settings()
    client = ExcedeClient(settings)

    print("Testing: Empty WHERE clause")
    print("Query: WHERE = '' (no filters)\n")

    criteria = DbSearchCriteria(
        where="",
        limit=3,
    )

    print("Criteria object:", criteria)
    print("Criteria as dict:", criteria.to_dict())
    print()

    try:
        result = client.dispatch(
            "excede_sdk.excede_api_client.api.service_order.post_api_search_service_order_header",
            body=criteria,
        )

        print(f"Result type: {type(result)}")
        print(f"Result: {result}\n")

        # Extract items
        if hasattr(result, 'items'):
            items = result.items
            print(f"Items attribute exists: {items is not None}")
            if items:
                print(f"Number of items: {len(items)}")
                if len(items) > 0:
                    print(f"First item type: {type(items[0])}")
                    print(f"First item: {items[0]}")
            else:
                print("Items is None or empty list")
        elif isinstance(result, dict):
            items = result.get('items') or result.get('Items')
            print(f"Result is dict, items key: {items is not None}")
            if items:
                print(f"Number of items: {len(items)}")
        else:
            print("Result has no items attribute and is not a dict")

    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
