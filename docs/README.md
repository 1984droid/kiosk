# Excede Backend Documentation

Welcome to the Excede Backend documentation. This directory contains all guides, setup instructions, and reference materials.

## 📚 Documentation Index

### 🚀 Setup & Installation

- **[Windows Service Setup](setup/WINDOWS_SERVICE_SETUP.md)** - Install as Windows service
- **[Scheduler Setup](setup/SCHEDULER_SETUP.md)** - Configure Windows Task Scheduler
- **[Scripts Guide](setup/SCRIPTS_README.md)** - Overview of utility scripts

### 📖 User Guides

- **[Migration Guide](guides/MIGRATION_GUIDE.md)** - Migrating from old systems
- **[WIP Reports Guide](guides/WIP_REPORTS.md)** - Work-in-progress reporting
- **[Multiple Schedules](guides/WIP_MULTIPLE_SCHEDULES.md)** - Setting up multiple report schedules
- **[Daily Task Setup](guides/DAILY_TASK_SETUP.md)** - Configuring daily automated tasks
- **[Excede Client Comparison](guides/EXCEDE_CLIENT_COMPARISON.md)** - SDK client comparison

## 🏗️ Architecture

### System Components

1. **FastAPI Backend** - Main API server (port 8000)
2. **Data Refresher Service** - Background cache warmer
3. **Redis Cache** - Shared cache (port 6969)
4. **Excede SDK** - API client library

### API Endpoints

- `/api/v1/service_orders` - Service order operations
- `/api/v1/kiosk` - Kiosk dashboards
- `/api/v1/dashboard` - Department dashboards
- `/api/v1/wip` - WIP reports
- `/api/v1/batch-ro` - Batch RO sync
- `/api/v1/sales-reports` - Sales commission reports
- `/api/v1/billed-analytics` - Revenue analytics
- `/api/v1/vehicle-history` - Vehicle service history
- `/api/v1/customer-dedupe` - Customer deduplication

## 🔧 Configuration

### Environment Variables

See `.env.example` in the root directory for all configuration options.

### Config Files

Located in `config/` directory:

- `branch_emails_scheduled.json` - Email delivery schedules
- `branch_goals.json` - Performance targets
- `customer_whitelist.json` - Customer filters
- `daily_sales_report.json` - Sales report config
- `customer_fee_config.json` - Fee configurations

## 🧪 Testing

### Running Tests

```bash
# All tests
pytest

# Integration tests only
pytest tests/integration/

# Specific test file
pytest tests/integration/test_billed_analytics.py

# With coverage
pytest --cov=app tests/
```

## 📊 Monitoring

### Logs

Logs are stored in `logs/` directory:

- `backend_stdout.log` - Application output
- `backend_stderr.log` - Application errors
- `data_refresher_stdout.log` - Refresher output
- `data_refresher_stderr.log` - Refresher errors
- `batch_ro.log` - Batch RO sync logs

### Cache Monitoring

```bash
# Check Redis connection
redis-cli -p 6969 PING

# View all cache keys
redis-cli -p 6969 KEYS "kiosk:*"

# Check cache stats
curl http://localhost:8000/api/v1/kiosk/cache/stats
```

## 🔐 Security

- API keys managed via `app/core/api_keys.py`
- Permissions system in `app/core/permissions.py`
- Customer whitelisting for sensitive reports
- Environment-based configuration

## 🛠️ Development

### Code Style

- **Black** - Code formatting (88 char line length)
- **isort** - Import sorting
- **mypy** - Type checking
- **pytest** - Testing framework

### Git Workflow

1. Create feature branch
2. Make changes
3. Run tests and formatting
4. Commit with descriptive message
5. Create pull request

## 📞 Support

For issues or questions:

1. Check the relevant guide in `docs/guides/`
2. Review logs in `logs/` directory
3. Check Redis cache status
4. Contact development team

## 🔄 Updates

### Version History

- **v2.0.0** - Major reorganization and cleanup
- **v1.1.9** - Previous stable release
- **v1.1.4** - Earlier version

### Updating

```bash
# Pull latest changes
git pull origin master

# Update dependencies
pip install -r requirements.txt --upgrade

# Restart services
# (See Windows Service Setup guide)
```

## 📝 Contributing

1. Follow code style guidelines (Black, isort)
2. Add tests for new features
3. Update documentation
4. Use conventional commit messages
5. Keep changes focused and atomic

## 📄 License

Proprietary - Internal use only
