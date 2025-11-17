#excede_sdk/client.py

from __future__ import annotations

from typing import Any, Callable, Optional, Tuple, Union

from .auth import AuthError, ExcedeTokenProvider
from .call import call_parsed
from .config import Settings
from .excede_api_client.client import AuthenticatedClient

Timeout = Union[int, float, Tuple[float, float]]
TokenGetter = Callable[[], str]


class ExcedeClient:
    """
    Thin wrapper over the excede_api_client AuthenticatedClient.

    Responsibilities:
    - Construct AuthenticatedClient with correct base URL, timeout, and SSL settings.
    - Decide how to get a bearer token (static from settings or via /api/token).
    - Provide:
        - `call(...)` for direct use with sync_detailed functions.
        - `dispatch(...)` for "import by string" usage.
        - `get_token()` for testing / diagnostics.
    """

    def __init__(
        self,
        settings: Settings,
        token_getter: Optional[TokenGetter] = None,
    ) -> None:
        self._settings = settings

        if token_getter is not None:
            self._token_getter = token_getter
        elif settings.auth_token:
            # Static token from env / .env
            self._token_getter = lambda: settings.auth_token  # type: ignore[return-value]
        else:
            # Build a token provider from credentials
            creds = settings.to_credentials()
            self._token_getter = ExcedeTokenProvider(creds).get_token

        if self._token_getter is None:
            raise AuthError(
                "No auth_token configured and not enough credentials to call /api/token."
            )

    # ------------------------------------------------------------------ #
    # Internal helpers
    # ------------------------------------------------------------------ #

    def _build_http_client(self) -> AuthenticatedClient:
        """
        Build a fresh AuthenticatedClient for each high-level call.

        This is simple and avoids token-refresh/header-sync issues at the cost
        of a bit of overhead. You can optimize later if needed.
        """
        token = self._token_getter()
        return AuthenticatedClient(
            base_url=str(self._settings.base_url).rstrip("/"),
            token=token,
            timeout=self._settings.request_timeout,
            verify_ssl=self._settings.verify_ssl,
        )

    # ------------------------------------------------------------------ #
    # Public API
    # ------------------------------------------------------------------ #

    def call(self, detailed_fn: Callable[..., Any], /, **kwargs: Any) -> Any:
        """
        Call a excede_api_client `sync_detailed(...)` function and return the parsed result.

        Example:
            from Excede-Backend.excede_api_client.api.service_order.post_api_search_service_order_header import sync_detailed
            from Excede-Backend.excede_api_client.models import DbSearchCriteria

            settings = Settings()
            sdk = ExcedeClient(settings)

            criteria = DbSearchCriteria(where="BrnId = '01'", order_by="DteSlsOrder", limit=100)
            result = sdk.call(sync_detailed, body=criteria)
        """
        client = self._build_http_client()
        return call_parsed(detailed_fn, client=client, **kwargs)

    def dispatch(self, import_path: str, /, **kwargs: Any) -> Any:
        """
        Import a excede_api_client endpoint by dotted path and call it.

        Example:
            sdk.dispatch(
                "Excede-Backend.excede_api_client.api.service_order.post_api_search_service_order_header",
                body=criteria,
            )
        """
        import importlib

        mod = importlib.import_module(import_path)
        fn = getattr(mod, "sync_detailed", None)
        if fn is None:
            raise AttributeError(f"{import_path} has no sync_detailed")
        return self.call(fn, **kwargs)

    def get_token(self) -> str:
        """
        Expose the current token (mainly for testing / diagnostics).
        If you use a static token, this just returns that value.
        If you use ExcedeTokenProvider, this ensures a valid token is returned.
        """
        return self._token_getter()
