# app/core/security.py
from fastapi import Depends, HTTPException, Security, Request
from fastapi.security import APIKeyHeader
from starlette.status import HTTP_403_FORBIDDEN

from app.core.config import ApiSettings, get_api_settings


api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


def get_api_key(
    request: Request,
    api_key_header_value: str | None = Security(api_key_header),
    settings: ApiSettings = Depends(get_api_settings),
) -> str:
    # Allow local network access without API key
    client_ip = request.client.host if request.client else None
    if client_ip and (
        client_ip.startswith("192.168.") or  # Local network
        client_ip.startswith("10.") or       # Private network
        client_ip.startswith("172.") or      # Private network
        client_ip == "127.0.0.1" or          # Localhost
        client_ip == "::1"                   # IPv6 localhost
    ):
        return "local-network"

    # For external access, require API key
    if settings.api_key and api_key_header_value == settings.api_key:
        return api_key_header_value or ""

    raise HTTPException(
        status_code=HTTP_403_FORBIDDEN,
        detail="Invalid or missing API key",
    )
