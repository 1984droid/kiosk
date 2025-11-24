"""Test script to verify API settings are loaded correctly"""
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.core.config import get_api_settings

def main():
    settings = get_api_settings()

    print("=== API Settings ===")
    print(f"API Key: {settings.api_key}")
    print(f"CORS Origins: {settings.cors_origins}")
    print()

    if settings.api_key == "change-me":
        print("⚠️  WARNING: API key is still the default value!")
        print("   Check your .env file has API_API_KEY set")
    else:
        print("✅ API key loaded from .env successfully")

    print()
    print("Expected in .env file:")
    print("  API_API_KEY=your-secure-api-key-change-me-123456")
    print()
    print("Note: Pydantic combines env_prefix ('API_') + field_name ('api_key')")
    print("      So it looks for: API_API_KEY")

if __name__ == "__main__":
    main()
