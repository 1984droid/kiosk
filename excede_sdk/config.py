# excede_sdk/config.py
from __future__ import annotations

from typing import Optional

from pydantic import AnyHttpUrl
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Base configuration for talking to Excede.

    Environment variables (from .env or real env):

      EXCEDE_BASE_URL
      EXCEDE_AUTH_TOKEN            (optional, if you want to bypass /api/token)
      EXCEDE_CLIENT_ID
      EXCEDE_TENANT_ID             (often empty string)
      EXCEDE_BRANCH_ID
      EXCEDE_SUBJECT_TYPE
      EXCEDE_SUBJECT
      EXCEDE_PASSWORD
      EXCEDE_ALTERNATE_SUBJECT
      EXCEDE_VERIFY_SSL
      EXCEDE_REQUEST_TIMEOUT       (seconds, float/int)
    """

    # With env_prefix="EXCEDE_", this expects EXCEDE_BASE_URL
    base_url: AnyHttpUrl

    # If you already have a token, you can set it here and skip /api/token
    auth_token: Optional[str] = None

    client_id: Optional[str] = None
    tenant_id: Optional[str] = ""   # Excede expects tenant_id even if empty
    branch_id: Optional[str] = None
    subject_type: str = "Employee"
    subject: Optional[str] = None
    password: Optional[str] = None
    alternate_subject: Optional[str] = None

    verify_ssl: bool = True
    request_timeout: float = 20.0

    model_config = SettingsConfigDict(
        env_file=".env",          # load from .env in repo root
        env_prefix="EXCEDE_",     # map fields -> EXCEDE_* vars
        extra="ignore",
        case_sensitive=False,
    )

    def __repr__(self) -> str:
        return (
            f"Settings(base_url={self.base_url!r}, "
            f"auth_token={'***' if self.auth_token else None}, "
            f"client_id={self.client_id!r}, tenant_id={self.tenant_id!r}, "
            f"branch_id={self.branch_id!r}, "
            f"subject_type={self.subject_type!r}, "
            f"subject={self.subject!r}, "
            f"alternate_subject={self.alternate_subject!r}, "
            f"verify_ssl={self.verify_ssl}, timeout={self.request_timeout})"
        )

    def to_credentials(self):
        """
        Convert settings into ExcedeCredentials for the token provider.
        Used by ExcedeClient.__init__.
        """
        from .auth import ExcedeCredentials

        return ExcedeCredentials(
            base_url=str(self.base_url),
            client_id=self.client_id,
            tenant_id=self.tenant_id,
            branch_id=self.branch_id,
            subject_type=self.subject_type,
            subject=self.subject,
            password=self.password,
            alternate_subject=self.alternate_subject,
            verify_ssl=self.verify_ssl,
        )
