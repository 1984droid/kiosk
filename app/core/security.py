# app/core/security.py
from fastapi import Depends, HTTPException, Security
from fastapi.security import APIKeyHeader
from starlette.status import HTTP_403_FORBIDDEN

from app.core.config import ApiSettings, get_api_settings


api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


def get_api_key(
    api_key_header_value: str | None = Security(api_key_header),
    settings: ApiSettings = Depends(get_api_settings),
) -> str:
    if settings.api_key and api_key_header_value == settings.api_key:
        return api_key_header_value or ""

    raise HTTPException(
        status_code=HTTP_403_FORBIDDEN,
        detail="Invalid or missing API key",
    )
