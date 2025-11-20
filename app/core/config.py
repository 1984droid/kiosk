# app/core/config.py
from functools import lru_cache
from typing import List

from pydantic_settings import BaseSettings, SettingsConfigDict


class ApiSettings(BaseSettings):
    """API configuration settings loaded from environment variables"""
    
    # Security
    api_key: str = "change-me"
    
    # CORS - Configure for your network
    # Examples:
    #   - Development: ["*"]
    #   - Production: ["http://192.168.1.0/24", "http://10.0.0.0/8"]
    cors_origins: List[str] = ["*"]
    
    # Server
    environment: str = "production"  # development, staging, production
    debug: bool = False
    
    # Rate limiting (requests per minute per IP)
    rate_limit_enabled: bool = False
    rate_limit_requests: int = 100
    
    # Timeouts
    request_timeout: int = 30
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="API_",
        extra="ignore",
    )


@lru_cache
def get_api_settings() -> ApiSettings:
    """Get cached API settings"""
    return ApiSettings()
