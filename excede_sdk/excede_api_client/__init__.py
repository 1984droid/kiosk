# excede_sdk/excede_api_client/__init__.py
"""
Re-export excede_api_client API + models under a stable namespace.

You can do:
    from excede_sdk.excede_api_client import models, api
"""

from . import models, api

__all__ = ["models", "api"]
