"""
Production server runner for WINDOWS using Uvicorn.
For Windows deployment without Gunicorn (which is Unix-only).
"""
import sys
import os
from pathlib import Path

# Ensure logs directory exists
Path("logs").mkdir(exist_ok=True)

def main():
    """Run the production server with Uvicorn"""
    print("=" * 60)
    print("Starting Excede Backend API - PRODUCTION MODE (Windows)")
    print("=" * 60)

    # Check if uvicorn is installed
    try:
        import uvicorn
    except ImportError:
        print("ERROR: uvicorn not installed. Installing...")
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "uvicorn[standard]"])
        import uvicorn

    print("\nServer Configuration:")
    print("  - Workers: 1 (single process)")
    print("  - Host: 0.0.0.0")
    print("  - Port: 8000")
    print("  - Log Level: info")
    print("\nServer will be accessible at:")
    print("  - Local: http://localhost:8000")
    print("  - Network: http://YOUR_IP:8000")
    print("  - Health: http://localhost:8000/health")
    print("  - Docs: http://localhost:8000/docs")
    print("\nPress Ctrl+C to stop\n")
    print("=" * 60)
    print()

    try:
        # Run with uvicorn (Windows-compatible)
        uvicorn.run(
            "app.main:app",
            host="0.0.0.0",
            port=8000,
            log_level="info",
            access_log=True,
            # Use reload=False in production for stability
            reload=False,
            # Server headers
            server_header=False,
            date_header=True,
        )
    except KeyboardInterrupt:
        print("\n\nShutting down gracefully...")
    except Exception as e:
        print(f"\nERROR: Server failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
