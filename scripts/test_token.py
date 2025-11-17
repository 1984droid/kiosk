"""
Quick manual test to verify settings + token retrieval.

Usage:
    # 1) Set up .env with EXCEDE_BASE_URL and either EXCEDE_AUTH_TOKEN
    #    or EXCEDE_CLIENT_ID / EXCEDE_SUBJECT / EXCEDE_PASSWORD / EXCEDE_BRANCH_ID.
    # 2) Run:
    #       python scripts/test_token.py
"""

from __future__ import annotations

import httpx

from excede_sdk import Settings, ExcedeClient


def main() -> None:
    settings = Settings()
    sdk = ExcedeClient(settings)

    # 1) Just get a token
    token = sdk.get_token()
    print("Token (first 32 chars):", token[:32] + ("..." if len(token) > 32 else ""))
    print("Base URL:", settings.base_url)

    # 2) Optionally validate it against GET /api/token
    url = str(settings.base_url).rstrip("/") + "/api/token"
    headers = {"Authorization": f"Bearer {token}"}

    print(f"Validating token with GET {url} ...")
    with httpx.Client(verify=settings.verify_ssl, timeout=10.0) as client:
        resp = client.get(url, headers=headers)

    print("Status code:", resp.status_code)
    if resp.status_code == 200:
        print("Token appears valid ✅")
    else:
        print("Token validation failed or returned unexpected status ❌")


if __name__ == "__main__":
    main()
