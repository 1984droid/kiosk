"""Application configuration using Pydantic settings."""

from typing import List
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Database
    database_url: str = Field(
        default="sqlite+aiosqlite:///./excede_v3.db",
        description="Database connection URL",
    )
    database_pool_size: int = Field(default=20, description="Database pool size")
    database_max_overflow: int = Field(default=10, description="Database max overflow")

    # Excede API
    excede_api_url: str = Field(..., description="Excede API base URL")
    excede_api_key: str = Field(..., description="Excede API key")
    excede_api_timeout: int = Field(default=30, description="API timeout in seconds")

    # Application
    debug: bool = Field(default=False, description="Debug mode")
    log_level: str = Field(default="INFO", description="Logging level")
    api_v1_prefix: str = Field(default="/api/v1", description="API v1 prefix")
    cors_origins: List[str] = Field(
        default=["http://localhost:3000"],
        description="CORS allowed origins",
    )

    # Security
    secret_key: str = Field(..., description="Secret key for signing")
    api_key_god: str = Field(..., description="God-level API key")
    api_key_admin: str = Field(..., description="Admin API key")
    api_key_viewer: str = Field(..., description="Viewer API key")

    # Performance
    sync_interval_seconds: int = Field(
        default=300,
        description="Data sync interval in seconds",
    )


# Global settings instance
settings = Settings()
