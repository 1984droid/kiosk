# app/core/config.py
from functools import lru_cache
from typing import List

from pydantic_settings import BaseSettings, SettingsConfigDict


class ApiSettings(BaseSettings):
    # Simple API key for now; you can swap to OAuth later
    api_key: str = "change-me"

    # CORS etc if needed
    cors_origins: List[str] = ["*"]

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="API_",
        extra="ignore",
    )


@lru_cache
def get_api_settings() -> ApiSettings:
    return ApiSettings()
