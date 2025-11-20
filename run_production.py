"""
Production server runner using Gunicorn with Uvicorn workers.
For high-performance, multi-worker deployment.
"""
import subprocess
import sys
import os
from pathlib import Path

# Ensure logs directory exists
Path("logs").mkdir(exist_ok=True)

def main():
    """Run the production server with Gunicorn"""
    print("=" * 60)
    print("Starting Excede Backend API - PRODUCTION MODE")
    print("=" * 60)

    # Check if gunicorn is installed
    try:
        import gunicorn
    except ImportError:
        print("ERROR: gunicorn not installed. Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "gunicorn"])

    # Run with gunicorn
    cmd = [
        "gunicorn",
        "app.main:app",
        "-c", "gunicorn.conf.py",
    ]

    print(f"\nStarting server with command: {' '.join(cmd)}")
    print("\nServer will be accessible at:")
    print("  - Local: http://localhost:8000")
    print("  - Network: http://YOUR_IP:8000")
    print("  - Health: http://YOUR_IP:8000/health")
    print("  - Docs: http://YOUR_IP:8000/docs")
    print("\nLogs location:")
    print("  - Access: logs/access.log")
    print("  - Error: logs/error.log")
    print("\nPress Ctrl+C to stop\n")
    print("=" * 60)

    try:
        subprocess.run(cmd, check=True)
    except KeyboardInterrupt:
        print("\n\nShutting down gracefully...")
    except subprocess.CalledProcessError as e:
        print(f"\nERROR: Server failed with exit code {e.returncode}")
        sys.exit(e.returncode)

if __name__ == "__main__":
    main()
