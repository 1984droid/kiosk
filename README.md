# Excede Backend API

FastAPI-based backend service for Excede service order management, kiosk dashboards, WIP reports, and business analytics.

## Features

- **Service Orders** - Service order operations, details, and management
- **Dashboard** - Department dashboards and DWIP (Daily Work In Progress)
- **Kiosk** - Real-time shop floor dashboards for technicians and service writers
- **WIP Reports** - Work-in-progress reporting with automated PDF generation and email delivery
- **Batch RO** - AutoIntegrate invoice sync and reconciliation
- **Parts Management** - Managed and tape parts search
- **Sales Reports** - Commission reports and sales analytics
- **Billed Analytics** - Revenue analytics and performance tracking
- **Vehicle History** - Service history and cost of ownership analysis
- **Customer Deduplication** - Duplicate detection and merging

## Tech Stack

- **FastAPI** - Modern Python web framework
- **Pydantic v2** - Data validation and serialization
- **Redis** - Caching layer (port 6969)
- **ReportLab** - PDF generation
- **Excede SDK** - Custom API client for Excede integration
- **Python 3.13**

## Project Structure

```
ExcedeBackend/
├── app/                    # Main application
│   ├── api/v1/            # API endpoints
│   ├── services/          # Business logic
│   ├── schemas/           # Pydantic models
│   ├── infrastructure/    # External integrations
│   └── background/        # Background workers
├── excede_sdk/            # Excede API SDK
├── tests/                 # Tests
│   └── integration/       # Integration tests
├── scripts/               # Utility scripts
│   ├── setup/            # Installation scripts
│   ├── workflows/        # Automated workflows
│   ├── maintenance/      # Maintenance scripts
│   └── batch/            # Windows batch files
├── docs/                  # Documentation
│   ├── setup/            # Setup guides
│   └── guides/           # User guides
└── config/               # Configuration files
```

## Quick Start

### Prerequisites

- Python 3.13+
- Redis (running on port 6969)
- Access to Excede API

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ExcedeBackend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your credentials
   ```

5. **Start Redis**
   ```bash
   redis-server --port 6969
   ```

### Running the Application

**Development Server:**
```bash
python run_server.py
```
API available at: http://localhost:8000

**Production (Windows):**
```bash
python run_production_windows.py
```

**Production (Linux/Mac):**
```bash
python run_production.py
```

### Background Services

**Data Refresher Service** (keeps cache warm):
```bash
python data_refresher_service.py
```

## API Documentation

Once running, visit:
- **Interactive Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Configuration

### Environment Variables

See `.env.example` for all available configuration options.

### Config Files

- `config/branch_emails_scheduled.json` - Email schedules for WIP reports
- `config/branch_goals.json` - Branch performance targets
- `config/customer_whitelist.json` - Customer whitelist for reports
- `config/daily_sales_report.json` - Sales report configuration

## Development

### Running Tests

```bash
pytest tests/
```

### Code Formatting

```bash
# Format code
black app/ excede_sdk/

# Sort imports
isort app/ excede_sdk/

# Type checking
mypy app/
```

## Scripts

### Setup Scripts (`scripts/setup/`)
- Windows service installation
- Task scheduler setup
- Multiple schedule configuration

### Workflows (`scripts/workflows/`)
- Daily/monthly sales report workflows
- WIP email automation
- Invoice synchronization

### Maintenance (`scripts/maintenance/`)
- Cache refresh utilities
- Server management
- Log monitoring

## Documentation

Detailed documentation available in `docs/`:
- [Installation Guide](docs/setup/WINDOWS_SERVICE_SETUP.md)
- [Scheduler Setup](docs/setup/SCHEDULER_SETUP.md)
- [Migration Guide](docs/guides/MIGRATION_GUIDE.md)
- [WIP Reports Guide](docs/guides/WIP_REPORTS.md)

## Architecture

### Caching Strategy

- **Redis** - Shared cache across all workers (port 6969)
- **TTL**: 5 minutes for kiosk data, 24 hours for analytics
- **Data Refresher** - Background service keeps cache warm

### API Structure

- **RESTful endpoints** - Standard HTTP methods
- **Pydantic validation** - Request/response validation
- **Dependency injection** - Clean service layer
- **Background tasks** - Non-blocking operations

## Troubleshooting

### Redis Connection Issues
Ensure Redis is running on port 6969:
```bash
redis-cli -p 6969 PING
```

### Cache Issues
Clear Redis cache:
```bash
redis-cli -p 6969 FLUSHDB
```

### Service Issues
Check logs in `logs/` directory:
- `backend_stdout.log` - Application logs
- `data_refresher_stdout.log` - Refresher logs

## License

Proprietary - Internal use only

## Support

For issues or questions, contact the development team.
