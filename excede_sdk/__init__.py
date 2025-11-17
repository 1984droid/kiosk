# excede_sdk/__init__.py
"""
New, clean Excede SDK core.

Usage example:

    from excede_sdk import Settings, ExcedeClient

    settings = Settings()
    client = ExcedeClient(settings)
    token = client.get_token()
    print(token)

You can also use:
    from excede_sdk.excede_api_client import models, api
once you start mapping responses into your excede_api_client models.
"""

from .config import Settings
from .client import ExcedeClient
from .auth import AuthError, ExcedeCredentials, ExcedeTokenProvider
from .logging import get_logger, enable_httpx_debug

__all__ = [
    "Settings",
    "ExcedeClient",
    "AuthError",
    "ExcedeCredentials",
    "ExcedeTokenProvider",
    "get_logger",
    "enable_httpx_debug",
]
