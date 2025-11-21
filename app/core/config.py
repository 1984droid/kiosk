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

    # SMTP Email Settings (for WIP reports)
    smtp_host: str = "smtp.office365.com"
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    smtp_tls: bool = True

    # WIP Report Settings
    wip_sender_name: str = "WIP Reports"
    wip_subject_template: str = "Branch {brn} Work-in-Progress"
    wip_body_template: str = "Attached is the latest WIP PDF for branch {brn}."
    wip_prepared_by: str = "Josh Vanderlaan"
    wip_default_recipients: str = ""  # Comma or semicolon separated email addresses
    wip_output_directory: str = "./wip_reports"  # Directory for generated PDFs

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="API_",
        extra="ignore",
    )


@lru_cache
def get_api_settings() -> ApiSettings:
    """Get cached API settings"""
    return ApiSettings()
