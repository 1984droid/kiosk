"""
API Key Management with Role-Based Permissions

This module provides API key validation with different permission levels.
"""
from enum import Enum
from typing import Optional
import secrets


class ApiKeyRole(str, Enum):
    """API key permission levels."""
    GOD = "god"  # Full access to everything
    ADMIN = "admin"  # Customer dedupe + admin features
    MANAGER = "manager"  # Analytics, reports, some admin
    EXECUTIVE = "executive"  # Read-only analytics/reports
    VIEWER = "viewer"  # Kiosk/dashboards only (default public key)


class Permission(str, Enum):
    """Granular permissions."""
    # Dedupe permissions
    DEDUPE_VIEW = "dedupe:view"
    DEDUPE_ANALYZE = "dedupe:analyze"
    DEDUPE_APPROVE = "dedupe:approve"
    DEDUPE_MERGE = "dedupe:merge"

    # Analytics permissions
    ANALYTICS_VIEW = "analytics:view"
    ANALYTICS_EXPORT = "analytics:export"

    # Admin permissions
    ADMIN_USERS = "admin:users"
    ADMIN_SETTINGS = "admin:settings"


# Role → Permissions mapping
ROLE_PERMISSIONS = {
    ApiKeyRole.GOD: [
        # All permissions
        Permission.DEDUPE_VIEW,
        Permission.DEDUPE_ANALYZE,
        Permission.DEDUPE_APPROVE,
        Permission.DEDUPE_MERGE,
        Permission.ANALYTICS_VIEW,
        Permission.ANALYTICS_EXPORT,
        Permission.ADMIN_USERS,
        Permission.ADMIN_SETTINGS,
    ],
    ApiKeyRole.ADMIN: [
        Permission.DEDUPE_VIEW,
        Permission.DEDUPE_ANALYZE,
        Permission.DEDUPE_APPROVE,
        Permission.DEDUPE_MERGE,
        Permission.ANALYTICS_VIEW,
        Permission.ANALYTICS_EXPORT,
    ],
    ApiKeyRole.MANAGER: [
        Permission.DEDUPE_VIEW,  # Can view but not approve
        Permission.ANALYTICS_VIEW,
        Permission.ANALYTICS_EXPORT,
    ],
    ApiKeyRole.EXECUTIVE: [
        Permission.ANALYTICS_VIEW,
    ],
    ApiKeyRole.VIEWER: [
        # No special permissions (public dashboards only)
    ],
}


# Load environment variables
import os
from dotenv import load_dotenv
load_dotenv()

# API Keys database - reads from .env or uses defaults
API_KEYS = {}

# GOD key (you - Josh) - from .env: API_KEY_GOD
god_key = os.getenv("API_KEY_GOD", "god_key_josh_2024_secure_abc123")
API_KEYS[god_key] = {
    "role": ApiKeyRole.GOD,
    "name": "Josh Vanderlaan (Owner)",
    "description": "Full system access",
}

# ADMIN key - from .env: API_KEY_ADMIN
admin_key = os.getenv("API_KEY_ADMIN", "admin_key_secure_xyz789")
API_KEYS[admin_key] = {
    "role": ApiKeyRole.ADMIN,
    "name": "Admin User",
    "description": "Customer dedupe & admin access",
}

# MANAGER key - from .env: API_KEY_MANAGER
manager_key = os.getenv("API_KEY_MANAGER", "manager_key_secure_def456")
API_KEYS[manager_key] = {
    "role": ApiKeyRole.MANAGER,
    "name": "Branch Manager",
    "description": "Analytics & reporting access",
}

# EXECUTIVE key - from .env: API_KEY_EXECUTIVE
exec_key = os.getenv("API_KEY_EXECUTIVE", "exec_key_secure_ghi789")
API_KEYS[exec_key] = {
    "role": ApiKeyRole.EXECUTIVE,
    "name": "Executive User",
    "description": "Read-only analytics access",
}

# VIEWER key (public) - from .env: API_API_KEY
viewer_key = os.getenv("API_API_KEY", "your-secure-api-key-change-me-123456")
API_KEYS[viewer_key] = {
    "role": ApiKeyRole.VIEWER,
    "name": "Public Viewer",
    "description": "Kiosk & dashboard access only",
}


def validate_api_key(api_key: str) -> Optional[dict]:
    """
    Validate an API key and return its metadata.

    Returns None if key is invalid.
    """
    if not api_key:
        return None

    key_info = API_KEYS.get(api_key)
    if not key_info:
        return None

    return {
        "key": api_key,
        "role": key_info["role"],
        "name": key_info["name"],
        "description": key_info["description"],
        "permissions": ROLE_PERMISSIONS.get(key_info["role"], []),
    }


def has_permission(api_key: str, permission: Permission) -> bool:
    """Check if an API key has a specific permission."""
    key_info = validate_api_key(api_key)
    if not key_info:
        return False

    return permission in key_info["permissions"]


def generate_new_api_key(prefix: str = "key") -> str:
    """Generate a new secure API key."""
    random_part = secrets.token_urlsafe(32)
    return f"{prefix}_{random_part}"


# Helper function to add new keys (for you to use)
def create_new_key(role: ApiKeyRole, name: str, description: str = "") -> str:
    """
    Create a new API key with specified role.

    Example:
        new_key = create_new_key(ApiKeyRole.MANAGER, "John Smith", "Branch 120 Manager")
    """
    key = generate_new_api_key(role.value)
    print(f"\n🔑 NEW API KEY GENERATED:")
    print(f"Key: {key}")
    print(f"Role: {role.value}")
    print(f"Name: {name}")
    print(f"Description: {description}")
    print(f"\nAdd this to API_KEYS dict in app/core/api_keys.py:")
    print(f'    "{key}": {{')
    print(f'        "role": ApiKeyRole.{role.name},')
    print(f'        "name": "{name}",')
    print(f'        "description": "{description}",')
    print(f'    }},')
    return key


if __name__ == "__main__":
    # Test script - run with: python -m app.core.api_keys
    print("🔐 API Key System Test\n")

    # Test GOD key
    god_key = "god_key_josh_2024_secure_abc123"
    god_info = validate_api_key(god_key)
    print(f"✅ GOD Key: {god_info['name']} - {len(god_info['permissions'])} permissions")

    # Test permission check
    can_merge = has_permission(god_key, Permission.DEDUPE_MERGE)
    print(f"   Can merge duplicates: {can_merge}")

    # Generate new keys
    print("\n📝 Generate new keys:")
    print("\n# Example: Create a new manager key")
    print('create_new_key(ApiKeyRole.MANAGER, "Sarah Johnson", "Branch 130 Manager")')
