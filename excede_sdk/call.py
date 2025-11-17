from __future__ import annotations

from typing import Any, Callable


def call_parsed(detailed_fn: Callable[..., Any], /, **kwargs: Any) -> Any:
    """
    Call a excede_api_client sync_detailed(...) and return the parsed payload.

    - If the response object has .parsed, return that.
    - Else, inspect Content-Type and return JSON / text / bytes.
    """
    resp = detailed_fn(**kwargs)  # Response[T]

    parsed = getattr(resp, "parsed", None)
    if parsed is not None:
        return parsed

    headers = {k.lower(): v for k, v in getattr(resp, "headers", {}).items()}
    ctype = headers.get("content-type", "")
    content = getattr(resp, "content", b"")

    if "application/json" in ctype:
        import json
        return json.loads(content or b"null")

    try:
        return content.decode("utf-8")
    except Exception:
        return content

def parse_json_response(response: Any) -> Any:
    """
    Generic helper to pull JSON from httpx.Response
    (kept separate so you can reuse it in typed wrappers later).
    """
    # Here we assume `response` is httpx.Response
    return response.json()