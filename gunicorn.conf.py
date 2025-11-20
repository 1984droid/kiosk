"""
Gunicorn configuration file for production deployment.
"""
import multiprocessing
import os

# Server socket
bind = "0.0.0.0:8000"
backlog = 2048

# Worker processes
workers = int(os.getenv("WORKERS", multiprocessing.cpu_count() * 2 + 1))
worker_class = "uvicorn.workers.UvicornWorker"
worker_connections = 1000
max_requests = 10000
max_requests_jitter = 1000
timeout = 120
keepalive = 5

# Logging
accesslog = "logs/access.log"
errorlog = "logs/error.log"
loglevel = "info"
access_log_format = '%(h)s %(l)s %(u)s %(t)s "%(r)s" %(s)s %(b)s "%(f)s" "%(a)s" %(D)s'

# Process naming
proc_name = "excede-backend"

# Server mechanics
daemon = False
pidfile = None
umask = 0
user = None
group = None
tmp_upload_dir = None

# SSL (uncomment and configure if using HTTPS)
# keyfile = "/path/to/key.pem"
# certfile = "/path/to/cert.pem"

# Reload
reload = False  # Set to True for development only

# Preload app
preload_app = True

def on_starting(server):
    """Called just before the master process is initialized."""
    print("Excede Backend API starting...")

def when_ready(server):
    """Called just after the server is started."""
    print(f"Excede Backend API ready! Workers: {workers}")

def on_exit(server):
    """Called just before exiting Gunicorn."""
    print("Excede Backend API shutting down...")
