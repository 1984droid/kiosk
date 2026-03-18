"""
Debug script to see what service order data we're actually getting from Excede API
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Load .env
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)

# Add parent directory to sys.path for excede_sdk
parent_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(parent_dir))

try:
    from excede_sdk.client import ExcedeClient
    from excede_sdk.config import Settings
    from core.services.excede_client import ExcedeAPIClient

    print("=" * 80)
    print("Testing Service Order Fetch - Branch 170")
    print("=" * 80)

    # Initialize client
    settings = Settings()
    client = ExcedeClient(settings)
    api_client = ExcedeAPIClient(client)

    # Test 1: Try with double quotes (like v2 backend does)
    print("\nTest 1: Fetching with DOUBLE quotes...")
    where = 'BrnId eq "170" and Estimate eq 0'
    print(f"WHERE: {where}")

    orders = api_client.search_service_orders(where=where, limit=5)
    print(f"Found {len(orders)} orders")

    if orders:
        print("\nFirst order:")
        first = orders[0]
        print(f"  ID: {first.id}")
        print(f"  DateInvoice: {first.date_invoice}")
    else:
        print("No orders with Estimate eq 0")
        
        # Try without estimate filter
        print("\nTest 2: Without Estimate filter...")
        where2 = 'BrnId eq "170"'
        orders2 = api_client.search_service_orders(where=where2, limit=5)
        print(f"Found {len(orders2)} orders")

    print("\n" + "=" * 80)

except Exception as e:
    print(f"\nError: {e}")
    import traceback
    traceback.print_exc()
