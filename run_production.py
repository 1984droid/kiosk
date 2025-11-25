"""
Production server runner - Auto-detects Windows vs Unix.
- Windows: Uses Uvicorn (Gunicorn not supported)
- Unix/Linux: Uses Gunicorn with Uvicorn workers
"""
import subprocess
import sys
import os
from pathlib import Path
import platform

# Ensure logs directory exists
Path("logs").mkdir(exist_ok=True)

def run_windows():
    """Run with Uvicorn on Windows"""
    print("\n⚠️  Windows detected - Using Uvicorn")
    print("Note: For multi-worker setup on Windows, consider:")
    print("  1. Multiple Uvicorn instances behind IIS/nginx")
    print("  2. Deploying to Linux/Docker for Gunicorn support\n")

    try:
        import uvicorn
    except ImportError:
        print("Installing uvicorn...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "uvicorn[standard]"])
        import uvicorn

    print("Server Configuration:")
    print("  - Host: 0.0.0.0")
    print("  - Port: 8000")
    print("  - Workers: 1 (single process)")
    print("\nServer endpoints:")
    print("  - Health: http://localhost:8000/health")
    print("  - Docs: http://localhost:8000/docs")
    print("\nPress Ctrl+C to stop\n")
    print("=" * 60)

    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        log_level="info",
        access_log=True,
        reload=False,
    )

def run_unix():
    """Run with Gunicorn on Unix/Linux"""
    print("\n✓ Unix/Linux detected - Using Gunicorn\n")

    try:
        import gunicorn
    except ImportError:
        print("Installing gunicorn...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "gunicorn"])

    cmd = [
        "gunicorn",
        "app.main:app",
        "-c", "gunicorn.conf.py",
    ]

    print(f"Starting server: {' '.join(cmd)}")
    print("\nServer endpoints:")
    print("  - Health: http://localhost:8000/health")
    print("  - Docs: http://localhost:8000/docs")
    print("\nLogs:")
    print("  - Access: logs/access.log")
    print("  - Error: logs/error.log")
    print("\nPress Ctrl+C to stop\n")
    print("=" * 60)

    subprocess.run(cmd, check=True)

def main():
    """Run the production server"""
    print("=" * 60)
    print("Excede Backend API - PRODUCTION MODE")
    print("=" * 60)

    is_windows = platform.system() == "Windows"

    try:
        if is_windows:
            run_windows()
        else:
            run_unix()
    except KeyboardInterrupt:
        print("\n\nShutting down gracefully...")
    except subprocess.CalledProcessError as e:
        print(f"\nERROR: Server failed with exit code {e.returncode}")
        sys.exit(e.returncode)
    except Exception as e:
        print(f"\nERROR: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
