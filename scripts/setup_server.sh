#!/bin/bash
# Setup script for ExcedeBackend v3 on Linux server
# Run this on your Linux box with sudo

set -e  # Exit on error

echo "=========================================="
echo "ExcedeBackend v3 - Server Setup"
echo "=========================================="

# Check if running as root
if [ "$EUID" -ne 0 ]; then
    echo "Please run with sudo"
    exit 1
fi

# 1. Install Redis
echo ""
echo "Step 1: Installing Redis..."
apt-get update
apt-get install -y redis-server

# Configure Redis for production
echo "Configuring Redis..."
sed -i 's/^supervised no/supervised systemd/' /etc/redis/redis.conf
sed -i 's/^# maxmemory <bytes>/maxmemory 256mb/' /etc/redis/redis.conf
sed -i 's/^# maxmemory-policy noeviction/maxmemory-policy allkeys-lru/' /etc/redis/redis.conf

# Enable and start Redis
systemctl enable redis-server
systemctl restart redis-server
echo "✓ Redis installed and running"

# 2. Create PostgreSQL database and user
echo ""
echo "Step 2: Creating PostgreSQL database..."

# Create database user
sudo -u postgres psql -c "CREATE USER excede_v3 WITH PASSWORD 'change_this_password_123';" || echo "User may already exist"

# Create database
sudo -u postgres psql -c "CREATE DATABASE excede_v3_db OWNER excede_v3;" || echo "Database may already exist"

# Grant privileges
sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE excede_v3_db TO excede_v3;"

echo "✓ Database 'excede_v3_db' created with user 'excede_v3'"

# 3. Configure PostgreSQL for remote connections (if needed)
echo ""
echo "Step 3: Configuring PostgreSQL for network access..."

PG_VERSION=$(sudo -u postgres psql -t -c "SHOW server_version;" | cut -d. -f1 | xargs)
PG_CONF_DIR="/etc/postgresql/${PG_VERSION}/main"

# Backup original configs
cp ${PG_CONF_DIR}/postgresql.conf ${PG_CONF_DIR}/postgresql.conf.backup || true
cp ${PG_CONF_DIR}/pg_hba.conf ${PG_CONF_DIR}/pg_hba.conf.backup || true

# Allow connections from local network (adjust subnet as needed)
echo "host    excede_v3_db    excede_v3       192.168.0.0/16          scram-sha-256" >> ${PG_CONF_DIR}/pg_hba.conf
echo "host    excede_v3_db    excede_v3       10.0.0.0/8              scram-sha-256" >> ${PG_CONF_DIR}/pg_hba.conf

# Listen on all interfaces (or specific IP)
grep -q "^listen_addresses = '*'" ${PG_CONF_DIR}/postgresql.conf || \
    echo "listen_addresses = '*'" >> ${PG_CONF_DIR}/postgresql.conf

# Restart PostgreSQL
systemctl restart postgresql
echo "✓ PostgreSQL configured for network access"

# 4. Install Python dependencies (for Celery workers)
echo ""
echo "Step 4: Installing Python dependencies..."
apt-get install -y python3.11 python3.11-venv python3-pip

echo "✓ Python 3.11 installed"

# 5. Create application directories
echo ""
echo "Step 5: Creating application directories..."
mkdir -p /opt/excede-backend-v3
mkdir -p /var/log/excede-backend
mkdir -p /var/run/excede-backend

chown -R www-data:www-data /opt/excede-backend-v3
chown -R www-data:www-data /var/log/excede-backend
chown -R www-data:www-data /var/run/excede-backend

echo "✓ Application directories created"

# 6. Create systemd service files
echo ""
echo "Step 6: Creating systemd service files..."

# FastAPI service
cat > /etc/systemd/system/excede-backend-v3.service <<'EOF'
[Unit]
Description=ExcedeBackend v3 API
After=network.target postgresql.service redis-server.service

[Service]
Type=notify
User=www-data
Group=www-data
WorkingDirectory=/opt/excede-backend-v3
Environment="PATH=/opt/excede-backend-v3/.venv/bin"
ExecStart=/opt/excede-backend-v3/.venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8001 --workers 4
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# Celery worker service
cat > /etc/systemd/system/excede-celery-worker.service <<'EOF'
[Unit]
Description=ExcedeBackend v3 Celery Worker
After=network.target postgresql.service redis-server.service

[Service]
Type=forking
User=www-data
Group=www-data
WorkingDirectory=/opt/excede-backend-v3
Environment="PATH=/opt/excede-backend-v3/.venv/bin"
ExecStart=/opt/excede-backend-v3/.venv/bin/celery -A app.celery worker --loglevel=info --logfile=/var/log/excede-backend/celery-worker.log --pidfile=/var/run/excede-backend/celery-worker.pid
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# Celery beat service (scheduler)
cat > /etc/systemd/system/excede-celery-beat.service <<'EOF'
[Unit]
Description=ExcedeBackend v3 Celery Beat Scheduler
After=network.target redis-server.service

[Service]
Type=simple
User=www-data
Group=www-data
WorkingDirectory=/opt/excede-backend-v3
Environment="PATH=/opt/excede-backend-v3/.venv/bin"
ExecStart=/opt/excede-backend-v3/.venv/bin/celery -A app.celery beat --loglevel=info --logfile=/var/log/excede-backend/celery-beat.log --pidfile=/var/run/excede-backend/celery-beat.pid
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

systemctl daemon-reload
echo "✓ Systemd services created"

# 7. Create nginx configuration snippet
echo ""
echo "Step 7: Creating nginx configuration..."

cat > /etc/nginx/sites-available/excede-backend-v3 <<'EOF'
# ExcedeBackend v3 - API reverse proxy
upstream excede_backend_v3 {
    server 127.0.0.1:8001;
}

# Add this to your existing server block:
# location /api/ {
#     proxy_pass http://excede_backend_v3;
#     proxy_http_version 1.1;
#     proxy_set_header Upgrade $http_upgrade;
#     proxy_set_header Connection 'upgrade';
#     proxy_set_header Host $host;
#     proxy_cache_bypass $http_upgrade;
#     proxy_set_header X-Real-IP $remote_addr;
#     proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
#     proxy_set_header X-Forwarded-Proto $scheme;
# }
#
# # WebSocket support
# location /ws/ {
#     proxy_pass http://excede_backend_v3;
#     proxy_http_version 1.1;
#     proxy_set_header Upgrade $http_upgrade;
#     proxy_set_header Connection "upgrade";
#     proxy_set_header Host $host;
# }
EOF

echo "✓ Nginx config created at /etc/nginx/sites-available/excede-backend-v3"
echo "  (You'll need to manually add it to your existing nginx server block)"

# 8. Display connection info
echo ""
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "Database Connection Info:"
echo "  Host: localhost (or your server IP)"
echo "  Port: 5432"
echo "  Database: excede_v3_db"
echo "  User: excede_v3"
echo "  Password: change_this_password_123"
echo ""
echo "Connection String:"
echo "  postgresql+asyncpg://excede_v3:change_this_password_123@YOUR_SERVER_IP:5432/excede_v3_db"
echo ""
echo "Redis:"
echo "  redis://localhost:6379/0"
echo ""
echo "Next Steps:"
echo "  1. Update the password: sudo -u postgres psql -c \"ALTER USER excede_v3 WITH PASSWORD 'your_secure_password';\""
echo "  2. Test PostgreSQL: psql -h localhost -U excede_v3 -d excede_v3_db"
echo "  3. Test Redis: redis-cli ping"
echo "  4. Deploy your application to /opt/excede-backend-v3"
echo "  5. Enable services: systemctl enable excede-backend-v3 excede-celery-worker excede-celery-beat"
echo ""
echo "To view logs:"
echo "  journalctl -u excede-backend-v3 -f"
echo "  journalctl -u excede-celery-worker -f"
echo "  tail -f /var/log/excede-backend/celery-worker.log"
echo ""
