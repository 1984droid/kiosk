"""
Permission validation middleware for FastAPI routes.
"""
from fastapi import HTTPException, Header, Depends
from typing import Optional

from app.core.api_keys import validate_api_key, has_permission, Permission


def get_api_key_from_header(x_api_key: Optional[str] = Header(None)) -> Optional[str]:
    """Extract API key from header."""
    return x_api_key


def require_permission(permission: Permission):
    """
    Dependency to require a specific permission.

    Usage in routes:
        @router.post("/analyze", dependencies=[Depends(require_permission(Permission.DEDUPE_ANALYZE))])
    """
    def check_permission(api_key: Optional[str] = Depends(get_api_key_from_header)):
        if not api_key:
            raise HTTPException(
                status_code=401,
                detail="API key required. Please provide X-API-Key header.",
            )

        key_info = validate_api_key(api_key)
        if not key_info:
            raise HTTPException(
                status_code=401,
                detail="Invalid API key.",
            )

        if not has_permission(api_key, permission):
            raise HTTPException(
                status_code=403,
                detail=f"Insufficient permissions. Required: {permission.value}. Your role: {key_info['role'].value}",
            )

        return key_info

    return check_permission


def get_current_user(api_key: Optional[str] = Depends(get_api_key_from_header)) -> dict:
    """
    Get current user info from API key.

    Returns user info if valid, raises 401 if invalid.
    """
    if not api_key:
        raise HTTPException(
            status_code=401,
            detail="API key required.",
        )

    key_info = validate_api_key(api_key)
    if not key_info:
        raise HTTPException(
            status_code=401,
            detail="Invalid API key.",
        )

    return key_info


def get_current_user_optional(api_key: Optional[str] = Depends(get_api_key_from_header)) -> Optional[dict]:
    """
    Get current user info from API key (optional).

    Returns None if no key or invalid key (doesn't raise exception).
    """
    if not api_key:
        return None

    return validate_api_key(api_key)
