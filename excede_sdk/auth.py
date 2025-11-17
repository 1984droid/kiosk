# excede_sdk/auth.py
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
import time
from typing import Optional, Dict, Any

import httpx

from .logging import get_logger

log = get_logger(__name__)


class AuthError(Exception):
    """Raised when Excede authentication fails."""
    pass


@dataclass(frozen=True)
class ExcedeCredentials:
    base_url: str
    client_id: Optional[str] = None
    tenant_id: Optional[str] = None          # NEW
    branch_id: Optional[str] = None
    subject_type: str = "Employee"
    subject: Optional[str] = None
    password: Optional[str] = None
    alternate_subject: Optional[str] = None
    verify_ssl: bool = True


class ExcedeTokenProvider:
    """
    Owns the /api/token dance and caches the token until token_expires.
    """

    def __init__(self, creds: ExcedeCredentials) -> None:
        self._creds = creds
        self._token: Optional[str] = None
        self._expires_at: Optional[float] = None

    # ------------------------------------------------------------------ #
    # Public
    # ------------------------------------------------------------------ #

    def get_token(self) -> str:
        """
        Return a valid bearer token. Refresh if expired or missing.
        """
        if self._token is None or self._is_expired():
            self._refresh()
        return self._token  # type: ignore[return-value]

    # ------------------------------------------------------------------ #
    # Internals
    # ------------------------------------------------------------------ #

    def _is_expired(self) -> bool:
        if self._expires_at is None:
            return True
        return time.time() >= (self._expires_at - 30)

    def _refresh(self) -> None:
        url = self._creds.base_url.rstrip("/") + "/api/token"

        # inside ExcedeTokenProvider._refresh
        payload: Dict[str, Any] = {
            "client_id": self._creds.client_id,
            "tenant_id": self._creds.tenant_id if self._creds.tenant_id is not None else "",
            "branch_id": self._creds.branch_id,
            "subject_type": self._creds.subject_type,
            "subject": self._creds.subject,
            "password": self._creds.password,
            "alternate_subject": self._creds.alternate_subject,
        }
        # keep empty strings like tenant_id="", drop None values
        payload = {k: v for k, v in payload.items() if v is not None}

        # Log useful details without leaking password/token
        log.debug(
            "Requesting new token from %s (client_id=%r, tenant_id=%r, "
            "branch_id=%r, subject_type=%r, subject=%r, alternate_subject=%r)",
            url,
            payload.get("client_id"),
            payload.get("tenant_id"),
            payload.get("branch_id"),
            payload.get("subject_type"),
            payload.get("subject"),
            payload.get("alternate_subject"),
        )

        with httpx.Client(verify=self._creds.verify_ssl, timeout=15.0) as client:
            resp = client.post(url, json=payload)

        if resp.status_code == 401:
            log.error("Excede auth failed with 401: %s", resp.text)
            raise AuthError("Invalid Excede credentials (401)")

        try:
            resp.raise_for_status()
        except httpx.HTTPStatusError as exc:
            log.error("Excede auth failed: %s", exc)
            raise AuthError(f"Token request failed: {exc}") from exc

        data = resp.json()
        token = data.get("token")
        if not token:
            log.error("Token response missing 'token' field: %s", data)
            raise AuthError("Token endpoint did not return 'token'")

        expires_raw = data.get("token_expires")
        self._token = token
        self._expires_at = self._parse_expiry(expires_raw)

        log.info(
            "Obtained new token; expires at %s (raw=%r)",
            datetime.fromtimestamp(self._expires_at, tz=timezone.utc),
            expires_raw,
        )

    @staticmethod
    def _parse_expiry(expires_raw: Optional[str]) -> float:
        if not expires_raw:
            return time.time() + 3600

        # Example: "2025-11-14T17:03:42.2110505-05:00"
        expires_raw = expires_raw.replace("Z", "+00:00")
        dt = datetime.fromisoformat(expires_raw).astimezone(timezone.utc)
        return dt.timestamp()
