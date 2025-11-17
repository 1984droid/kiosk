# excede_sdk/excede_api_client/errors.py

from __future__ import annotations

from typing import Any


class UnexpectedStatus(Exception):
    """
    Raised by the generated client when the server returns a status code
    that's not one of the documented responses and
    Client.raise_on_unexpected_status is True.
    """

    def __init__(self, status_code: int, content: Any) -> None:
        self.status_code = status_code
        self.content = content
        super().__init__(f"Unexpected status code: {status_code}")
