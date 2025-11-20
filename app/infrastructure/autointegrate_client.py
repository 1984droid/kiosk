# app/infrastructure/autointegrate_client.py
"""
AutoIntegrate (Fleetio) API client wrapper.
Handles authentication via Selenium and provides high-level API methods.
"""
from __future__ import annotations

import contextlib
import json
import logging
import os
import threading
import time
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any, Optional

import requests
from requests import Session, Response
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

logger = logging.getLogger(__name__)


@dataclass
class AIConfig:
    """AutoIntegrate configuration."""

    # Authentication
    username: str = field(default_factory=lambda: os.getenv("AI_USERNAME", ""))
    password: str = field(default_factory=lambda: os.getenv("AI_PASSWORD", ""))

    # URLs
    login_url: str = field(default_factory=lambda: os.getenv("AI_LOGIN_URL", "https://online.autointegrate.com/Login"))
    api_base: str = field(default_factory=lambda: os.getenv("AI_API_BASE", "https://api.autointegrate.com"))

    # Selenium/Chrome
    headless: bool = field(default_factory=lambda: os.getenv("AI_HEADLESS", "1").lower() not in ("0", "false", "no"))
    window_size: str = field(default_factory=lambda: os.getenv("AI_WINDOW_SIZE", "1280,900"))
    chrome_binary: Optional[str] = field(default_factory=lambda: os.getenv("AI_CHROME_BINARY"))

    # Token management
    oidc_storage_key: str = field(default_factory=lambda: os.getenv(
        "AI_OIDC_STORAGE_KEY",
        "oidc.user:https://id.autointegrate.com:AutoIntegrateReact"
    ))
    login_wait_secs: int = field(default_factory=lambda: int(os.getenv("AI_LOGIN_WAIT", "30")))
    refresh_leeway_secs: int = field(default_factory=lambda: int(os.getenv("AI_REFRESH_LEEWAY", "120")))
    cache_path: Path = field(default_factory=lambda: Path(os.getenv("AI_TOKEN_CACHE_PATH", str(Path.home() / ".ai_auth_token.json"))))

    # HTTP
    request_timeout_secs: int = field(default_factory=lambda: int(os.getenv("AI_REQUEST_TIMEOUT", "30")))
    retry_total: int = field(default_factory=lambda: int(os.getenv("AI_RETRY_TOTAL", "4")))
    retry_backoff: float = field(default_factory=lambda: float(os.getenv("AI_RETRY_BACKOFF", "0.5")))


class AutoIntegrateClient:
    """
    AutoIntegrate API client with Selenium-based authentication.

    Handles:
    - Headless Chrome login to harvest OAuth tokens
    - Token caching and renewal
    - Automatic retry on 401
    - Request/response logging
    """

    def __init__(self, config: Optional[AIConfig] = None):
        self.config = config or AIConfig()

        if not self.config.username or not self.config.password:
            raise ValueError("AI_USERNAME and AI_PASSWORD must be set")

        self._token: Optional[str] = None
        self._expires_at: Optional[int] = None
        self._lock = threading.Lock()

        # Load cached token if available
        self._load_cache()

        # Initial login if no valid token
        if not self._token or self._needs_renew():
            logger.info("Performing initial AutoIntegrate login...")
            self._login_via_selenium()

    # ========================================================================
    # Public API
    # ========================================================================

    def request(self, method: str, url_or_path: str, **kwargs) -> Response:
        """Make an HTTP request with automatic token injection and retry on 401."""
        url = url_or_path if url_or_path.lower().startswith("http") else f"{self.config.api_base.rstrip('/')}/{url_or_path.lstrip('/')}"

        with self._session_for_one() as session:
            resp = session.request(method.upper(), url, **kwargs)

            # Retry once on 401
            if resp.status_code == 401:
                logger.warning("Got 401, forcing token renewal and retrying...")
                self.force_renew()
                with self._session_for_one() as session2:
                    resp = session2.request(method.upper(), url, **kwargs)

            return resp

    def get_session(self) -> Session:
        """Get a requests.Session with auto-Bearer injection."""
        session = self._new_session()
        original_request = session.request

        def wrapped_request(method: str, url: str, **kwargs) -> Response:
            self._ensure_valid_token()
            headers = dict(kwargs.pop("headers", {}) or {})
            headers["Authorization"] = f"Bearer {self._token}"
            return original_request(method, url, headers=headers, timeout=self.config.request_timeout_secs, **kwargs)

        session.request = wrapped_request  # type: ignore
        return session

    def access_token(self) -> str:
        """Return a valid access token."""
        self._ensure_valid_token()
        assert self._token, "Token missing after ensure"
        return self._token

    def force_renew(self) -> None:
        """Force a fresh login."""
        with self._lock:
            self._token = None
            self._expires_at = 0
        self._login_via_selenium()

    # ========================================================================
    # Token Management
    # ========================================================================

    def _needs_renew(self) -> bool:
        if not self._expires_at:
            return True
        return time.time() >= (float(self._expires_at) - self.config.refresh_leeway_secs)

    def _ensure_valid_token(self) -> None:
        with self._lock:
            if not self._token or not self._expires_at or self._needs_renew():
                self._login_via_selenium()

    def _load_cache(self) -> None:
        try:
            if self.config.cache_path.exists():
                data = json.loads(self.config.cache_path.read_text(encoding="utf-8"))
                token, exp = data.get("access_token"), data.get("expires_at")
                if token and exp and time.time() < float(exp) - self.config.refresh_leeway_secs:
                    self._token, self._expires_at = token, int(float(exp))
                    logger.info("Loaded AI token from cache")
        except Exception as e:
            logger.debug(f"Cache load failed: {e}")

    def _save_cache(self) -> None:
        try:
            if self._token and self._expires_at:
                self.config.cache_path.write_text(json.dumps({
                    "access_token": self._token,
                    "expires_at": int(self._expires_at),
                }), encoding="utf-8")
        except Exception as e:
            logger.debug(f"Cache save failed: {e}")

    # ========================================================================
    # Selenium Login
    # ========================================================================

    def _login_via_selenium(self) -> None:
        logger.info(f"Launching Chrome for AutoIntegrate login at {self.config.login_url}")

        with self._driver_context() as driver:
            driver.get(self.config.login_url)
            wait = WebDriverWait(driver, self.config.login_wait_secs)

            # Find and fill login form
            user_el = wait.until(self._any_locator(
                (By.ID, "Username"), (By.NAME, "Username"), (By.CSS_SELECTOR, "input[type='email']")
            ))
            pwd_el = wait.until(self._any_locator(
                (By.ID, "Password"), (By.NAME, "Password"), (By.CSS_SELECTOR, "input[type='password']")
            ))
            login_btn = wait.until(self._any_locator(
                (By.ID, "loginButton"), (By.CSS_SELECTOR, "button[type='submit']")
            ))

            user_el.clear()
            user_el.send_keys(self.config.username)
            pwd_el.clear()
            pwd_el.send_keys(self.config.password)
            login_btn.click()

            # Wait for redirect after login (URL changes)
            logger.info("Waiting for login redirect...")
            try:
                WebDriverWait(driver, self.config.login_wait_secs).until(
                    lambda d: "Login" not in d.current_url
                )
                # Give extra time for OIDC token to populate storage
                import time
                time.sleep(3)
            except Exception as e:
                logger.warning(f"Wait for redirect failed: {e}")

            logger.info(f"Current URL after login: {driver.current_url}")

            # Extract OIDC token from storage
            oidc = self._extract_oidc_token(driver)
            if not oidc:
                # Debugging: dump all storage
                logger.error("Failed to find OIDC token. Dumping storage:")
                logger.error(self._debug_dump_storage(driver))
                raise RuntimeError("Could not locate OIDC token in browser storage")

            self._apply_oidc_payload(oidc)
            self._save_cache()
            logger.info(f"AutoIntegrate login successful, token expires at {self._expires_at}")

    @contextlib.contextmanager
    def _driver_context(self):
        opts = Options()
        if self.config.headless:
            opts.add_argument("--headless=new")
        opts.add_argument("--disable-gpu")
        opts.add_argument("--no-sandbox")
        opts.add_argument("--disable-dev-shm-usage")  # Overcome limited resource problems
        opts.add_argument(f"--window-size={self.config.window_size}")
        opts.add_argument("--log-level=3")

        # Disable automation detection
        opts.add_experimental_option("excludeSwitches", ["enable-automation"])
        opts.add_experimental_option("useAutomationExtension", False)

        if self.config.chrome_binary:
            opts.binary_location = self.config.chrome_binary

        # ChromeDriverManager automatically downloads correct version matching your Chrome
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=opts)

        # Additional anti-detection: hide webdriver flag
        driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
            "source": """
                Object.defineProperty(navigator, 'webdriver', {
                    get: () => undefined
                })
            """
        })

        try:
            yield driver
        finally:
            with contextlib.suppress(Exception):
                driver.quit()

    def _extract_oidc_token(self, driver) -> Optional[dict]:
        """Extract OIDC token from sessionStorage/localStorage."""
        # Try exact key first
        raw = self._storage_get(driver, self.config.oidc_storage_key)
        if raw:
            try:
                obj = json.loads(raw)
                if isinstance(obj, dict) and obj.get("access_token"):
                    return obj
            except Exception:
                pass

        # Scan all storage for OIDC-like payloads
        js = """
        const out = {};
        for (const s of [window.sessionStorage, window.localStorage]) {
          for (let i = 0; i < s.length; i++) {
            const k = s.key(i);
            const v = s.getItem(k);
            if (!v) continue;
            try {
              const j = JSON.parse(v);
              if (j && (j.access_token || j.id_token || j.expires_at)) {
                out[k] = j;
              }
            } catch (e) {}
          }
        }
        return out;
        """
        data = driver.execute_script(js) or {}
        for key, payload in data.items():
            if isinstance(payload, dict) and payload.get("access_token"):
                return payload

        return None

    def _storage_get(self, driver, key: str):
        js = """
        try {
          return window.localStorage.getItem(arguments[0]) || window.sessionStorage.getItem(arguments[0]);
        } catch (e) { return null; }
        """
        return driver.execute_script(js, key)

    def _apply_oidc_payload(self, oidc: dict) -> None:
        token = oidc.get("access_token")
        exp = oidc.get("expires_at")
        if not token:
            raise RuntimeError("OIDC payload missing access_token")
        if not exp:
            # Compute from expires_in if present
            if "expires_in" in oidc:
                exp = int(time.time()) + int(oidc["expires_in"])
            else:
                raise RuntimeError("OIDC payload missing expires_at/expires_in")
        self._token = token
        self._expires_at = int(float(exp))

    def _debug_dump_storage(self, driver) -> str:
        """Dump all storage keys for debugging."""
        js = """
        const out = {localStorage: {}, sessionStorage: {}};
        try {
          for (let i = 0; i < window.localStorage.length; i++) {
            const k = window.localStorage.key(i);
            out.localStorage[k] = window.localStorage.getItem(k)?.substring(0, 100);
          }
        } catch (e) { out.localStorage_error = String(e); }
        try {
          for (let i = 0; i < window.sessionStorage.length; i++) {
            const k = window.sessionStorage.key(i);
            out.sessionStorage[k] = window.sessionStorage.getItem(k)?.substring(0, 100);
          }
        } catch (e) { out.sessionStorage_error = String(e); }
        return out;
        """
        data = driver.execute_script(js)
        return json.dumps(data, indent=2)

    @staticmethod
    def _any_locator(*locators):
        def _fn(driver):
            for how, what in locators:
                els = driver.find_elements(how, what)
                if els:
                    return els[0]
            return False
        return _fn

    # ========================================================================
    # HTTP Session
    # ========================================================================

    @contextlib.contextmanager
    def _session_for_one(self):
        session = self._new_session()
        try:
            yield session
        finally:
            with contextlib.suppress(Exception):
                session.close()

    def _new_session(self) -> Session:
        session = requests.Session()

        retry = Retry(
            total=self.config.retry_total,
            connect=self.config.retry_total,
            read=self.config.retry_total,
            backoff_factor=self.config.retry_backoff,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=frozenset(["GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS"]),
            raise_on_status=False,
        )
        session.mount("https://", HTTPAdapter(max_retries=retry))
        session.mount("http://", HTTPAdapter(max_retries=retry))

        # Browser-like headers
        session.headers.update({
            "Accept": "application/json, text/plain, */*",
            "User-Agent": "Mozilla/5.0",
            "Origin": "https://online.autointegrate.com",
            "Referer": "https://online.autointegrate.com/",
            "Accept-Language": "en-US,en;q=0.9",
            "x-autointegrate-enable-localization": "1",
        })

        original_request = session.request

        def wrapped_request(method: str, url: str, **kwargs) -> Response:
            self._ensure_valid_token()
            headers = dict(kwargs.pop("headers", {}) or {})
            headers.setdefault("x-autointegrate-correlationid", uuid.uuid4().hex[:12].upper())
            headers["Authorization"] = f"Bearer {self._token}"
            if "timeout" not in kwargs:
                kwargs["timeout"] = self.config.request_timeout_secs
            return original_request(method, url, headers=headers, **kwargs)

        session.request = wrapped_request  # type: ignore
        return session
