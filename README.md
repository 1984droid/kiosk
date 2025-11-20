# ExcedeBackend API

Production-ready FastAPI backend for Excede service order management and reporting.

## Features

- **Service Orders API** - Query and manage service orders
- **Dashboard API** - Real-time operational metrics
- **Calendar API** - Schedule and appointment management
- **WIP Reports** - Automated Work-in-Progress reporting and email delivery
- **Batch RO Operations** - Bulk operations on repair orders
- **RESTful Design** - Clean, consistent API patterns
- **Type Safety** - Full Pydantic validation
- **OpenAPI Docs** - Interactive API documentation at `/docs`

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
copy .env.example .env
notepad .env
```

Required settings:
```
USERNAME=your_excede_username
PASSWORD=your_excede_password
SERVER=your_excede_server
API_KEY=your_secure_api_key
```

### 3. Run the API

```bash
uvicorn app.main:app --reload
```

API will be available at `http://localhost:8000`

### 4. View Documentation

Open `http://localhost:8000/docs` for interactive API documentation.

## API Endpoints

### Service Orders

- `GET /api/v1/service-orders/open` - List open service orders
- `GET /api/v1/service-orders/{sls_id}` - Get order details
- `GET /api/v1/service-orders/{sls_id}/operations` - Get operations
- `GET /api/v1/service-orders/{sls_id}/items` - Get line items

### Dashboard

- `GET /api/v1/dashboard/summary` - Overall metrics
- `GET /api/v1/dashboard/by-branch` - Branch-level metrics

### Calendar

- `GET /api/v1/calendar/appointments` - List appointments
- `GET /api/v1/calendar/availability` - Check availability

### WIP Reports

- `GET /api/v1/wip/data` - Get WIP data for reporting
- `GET /api/v1/wip/stats` - Get branch statistics

See [docs/WIP_REPORTS.md](docs/WIP_REPORTS.md) for WIP automation details.

## WIP Report Automation

The WIP reporting system generates and emails PDF reports automatically.

**Quick Setup:**
```bash
# 1. Configure email settings in .env
# 2. Create branch_emails.json
# 3. Test manually
python scripts/send_wip_emails.py --all --dry-run

# 4. Setup daily schedule (run as Administrator)
.\scripts\setup_scheduled_task.ps1
```

**Manual Sending:**
```bash
# Send to specific branches
python scripts/send_wip_emails.py --branches 140,170,190

# Send to all branches
python scripts/send_wip_emails.py --all
```

See [docs/WIP_REPORTS.md](docs/WIP_REPORTS.md) for complete documentation.

## Project Structure

```
ExcedeBackend/
├── app/
│   ├── api/v1/          # API route handlers
│   ├── services/        # Business logic
│   │   ├── wip_service.py        # WIP data fetching
│   │   ├── pdf_generator.py     # PDF creation
│   │   └── email_service.py     # Email delivery
│   ├── infrastructure/  # External integrations
│   ├── mappers/         # DTO transformations
│   ├── schemas/         # Pydantic models
│   ├── core/           # Config & security
│   └── main.py         # FastAPI app
├── scripts/
│   ├── send_wip_emails.py           # WIP CLI tool
│   └── setup_scheduled_task.ps1     # Scheduler setup
├── docs/
│   └── WIP_REPORTS.md              # WIP documentation
├── excede_sdk/         # Excede SDK integration
├── .env.example        # Environment template
└── requirements.txt    # Python dependencies
```

## Configuration

All configuration is via `.env` file:

**Excede SDK:**
```
USERNAME=your_excede_username
PASSWORD=your_excede_password
SERVER=your_excede_server
PORT=8080
```

**API:**
```
API_KEY=your_secure_api_key
API_CORS_ORIGINS=["*"]
API_ENVIRONMENT=production
```

**SMTP (for WIP reports):**
```
API_SMTP_HOST=smtp.office365.com
API_SMTP_PORT=587
API_SMTP_USER=your_email@example.com
API_SMTP_PASSWORD=your_password
```

**WIP Reports:**
```
API_WIP_SENDER_NAME=WIP Reports
API_WIP_PREPARED_BY=Your Name
```

## Security

- **API Key Authentication** - All endpoints require `X-API-Key` header
- **CORS Configuration** - Adjust `API_CORS_ORIGINS` for your network
- **Environment Isolation** - Sensitive data in `.env` (not committed)

## Development

### Running in Development

```bash
uvicorn app.main:app --reload --log-level debug
```

### Running Tests

```bash
pytest
```

### Code Formatting

```bash
black app/
isort app/
```

## Deployment

### Production Server

```bash
# Install dependencies
pip install -r requirements.txt

# Run with Gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### Windows Service

Use NSSM (Non-Sucking Service Manager) to run as Windows service:

```powershell
nssm install ExcedeBackend "C:\Python\python.exe" "-m uvicorn app.main:app --host 0.0.0.0 --port 8000"
nssm set ExcedeBackend AppDirectory "C:\NextGenProjects\ExcedeBackend"
nssm start ExcedeBackend
```

## Monitoring

### Health Check

```bash
curl http://localhost:8000/health
```

### Logs

Application logs go to stdout. Configure logging in `app/main.py`.

### Metrics

Response times are tracked via `X-Process-Time` header.

## Troubleshooting

### API Not Starting

- Check `.env` file exists with Excede credentials
- Verify Excede server is accessible
- Check port 8000 is not in use

### WIP Emails Not Sending

- Verify SMTP settings in `.env`
- Check `branch_emails.json` exists
- Test with `--dry-run` first
- Review scheduled task logs in Event Viewer

### Connection Refused

- Ensure ExcedeBackend is running
- Check firewall settings
- Verify `API_KEY` matches between client and server

## Support

For issues or questions:
- Review logs in console output
- Check [docs/WIP_REPORTS.md](docs/WIP_REPORTS.md) for WIP-specific issues
- Contact: joshv@advfleet.com

## License

Proprietary - Internal use only
