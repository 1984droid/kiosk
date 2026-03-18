"""
Quick test to verify Excede API connection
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

# Now test the connection
try:
    from excede_sdk.client import ExcedeClient
    from excede_sdk.config import Settings

    print("=" * 80)
    print("Testing Excede API Connection")
    print("=" * 80)

    # Initialize client
    settings = Settings()
    print(f"\nBase URL: {settings.base_url}")
    print(f"Branch ID: {settings.branch_id}")
    print(f"Subject: {settings.subject}")

    client = ExcedeClient(settings)
    print("\nOK Client initialized successfully")

    # Try to get a token
    from core.services.excede_client import ExcedeAPIClient
    api_client = ExcedeAPIClient(client)

    print("\nOK API Client wrapper created")

    # Try a simple search (branches)
    print("\nTesting branch search...")
    branches = api_client.search_branches(limit=5)

    print(f"\nOK Found {len(branches)} branches")
    for brn in branches[:3]:
        print(f"  - {brn.id}: {brn.name}")

    print("\n" + "=" * 80)
    print("Connection Test PASSED!")
    print("=" * 80)

except Exception as e:
    print("\n" + "=" * 80)
    print("Connection Test FAILED")
    print("=" * 80)
    print(f"\nError: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
