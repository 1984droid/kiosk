# scripts/test_auth_token.py
"""
Test script to verify Excede /api/token auth via ExcedeClient.

Usage:
    1. Ensure .env has the correct EXCEDE_* values.
    2. Run:
           python -m scripts.test_auth_token
"""

from __future__ import annotations

import httpx

from excede_sdk import Settings, ExcedeClient, get_logger


def main() -> None:
    log = get_logger(__name__)

    settings = Settings()
    log.info("Loaded Settings: %r", settings)

    client = ExcedeClient(settings)

    # 1) Get a token via ExcedeTokenProvider
    token = client.get_token()
    print("Token (first 60 chars):", token[:60] + ("..." if len(token) > 60 else ""))

    # 2) Validate token with GET /api/token (same as your browser did)
    url = str(settings.base_url).rstrip("/") + "/api/token"
    headers = {"Authorization": f"Bearer {token}"}

    print(f"Validating token with GET {url} ...")
    with httpx.Client(verify=settings.verify_ssl, timeout=10.0) as http_client:
        resp = http_client.get(url, headers=headers)

    print("Status code:", resp.status_code)
    print("Response JSON:", resp.json())

    if resp.status_code == 200:
        print("Token appears valid ✅")
    else:
        print("Token validation failed or returned unexpected status ❌")


if __name__ == "__main__":
    main()
