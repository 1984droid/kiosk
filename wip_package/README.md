# WIP (Work In Progress) Report System Package

This package contains all the code and configuration for the WIP reporting system.

## Contents

### Core Services
- `services/wip_service.py` - Main WIP report service that fetches and transforms open service orders
- `services/email_service.py` - Email delivery service for sending reports
- `services/pdf_generator.py` - PDF generation for WIP reports
- `services/service_orders_service.py` - Service order data access layer

### API Endpoints
- `api/wip.py` - REST API endpoints for WIP report generation
- `api/wip_page.py` - Web dashboard page for viewing WIP reports

### Scripts
- `scripts/workflows/send_wip_emails.py` - Simple WIP email sender
- `scripts/workflows/send_wip_emails_scheduled.py` - Multi-group scheduled WIP sender
- `scripts/batch/send_wip_*.bat` - Windows batch scripts for scheduled tasks

### Configuration
- `config/branch_emails.json` - Simple branch-to-email mapping
- `config/branch_emails_scheduled.json` - Time-based group scheduling configuration

### Templates
- `templates/dwip.html` - HTML template for WIP dashboard page

## Dependencies

### External Services
- Excede API (via excede_sdk) - Source of service order data
- SMTP server - Email delivery

### Python Packages
- FastAPI - Web framework
- pandas - Data manipulation
- reportlab - PDF generation
- httpx - HTTP client (used by SDK)
- pydantic - Data validation

### Internal Dependencies
- `app.infrastructure.excede_client.ExcedeGateway` - Excede API wrapper
- `app.mappers.service_orders` - Data transformation mappers
- `app.schemas.service_orders` - Pydantic schemas
- `app.services.meta_service.MetaService` - Metadata lookup (branches, employees, statuses)
- `app.core.config` - Application settings

## Key Functionality

### WIP Service (`services/wip_service.py`)
1. **fetch_open_orders_summary()** - Fetches open service orders with basic tech count estimates
2. **fetch_with_accurate_tech_counts()** - Fetches with detailed item-level data (slower)
3. **transform_to_dataframe()** - Converts to pandas DataFrame
4. **build_summary_stats()** - Generates statistics text
5. **generate_branch_stats()** - Per-branch statistics

### Email Workflows
- **Simple**: Send to predefined recipients (`send_wip_emails.py`)
- **Scheduled**: Send to different groups at different times (`send_wip_emails_scheduled.py`)

## Environment Variables

Required in `.env`:
```
# Excede API
EXCEDE_BASE_URL=https://xxxxx.procedesoftware.com/ExcedeAPI
EXCEDE_CLIENT_ID=...
EXCEDE_SUBJECT=...
EXCEDE_PASSWORD=...
EXCEDE_REQUEST_TIMEOUT=120  # IMPORTANT: Must be high enough for large datasets

# Email (SMTP)
API_SMTP_HOST=smtp.office365.com
API_SMTP_PORT=587
API_SMTP_USER=...
API_SMTP_PASSWORD=...
API_SMTP_TLS=true

# WIP Settings
API_WIP_SENDER_NAME=WIP Reports
API_WIP_SUBJECT_TEMPLATE=Branch {brn} Work-in-Progress
API_WIP_PREPARED_BY=Your Name
```

## Known Issues (Solved)

### Issue: Timeout Errors on Large Datasets
**Problem**: `.env` had `EXCEDE_REQUEST_TIMEOUT_SECONDS=20` but SDK expects `EXCEDE_REQUEST_TIMEOUT`
**Solution**: Changed to `EXCEDE_REQUEST_TIMEOUT=120` (or higher for very large datasets)

### Issue: Script Import Errors
**Problem**: `send_wip_emails_scheduled.py` had wrong path calculation
**Solution**: Changed `sys.path.insert(0, str(Path(__file__).parent.parent))` to `.parent.parent.parent`

### Issue: Batch Scripts Failing
**Problem**: Scripts used wrong Python path and wrong script location
**Solution**:
- Changed `C:\Python314\python.exe` to `.venv\Scripts\python.exe`
- Changed `scripts\send_wip_emails_scheduled.py` to `scripts\workflows\send_wip_emails_scheduled.py`

## Usage Examples

### Via API
```bash
# Generate WIP report for branch 140
curl -X POST "http://localhost:8000/api/v1/wip/generate?branch_ids=140" \
  -H "X-API-Key: your-api-key"
```

### Via Script
```bash
# Send to specific group
python scripts/workflows/send_wip_emails_scheduled.py --group daily_teegardin

# Send to all groups
python scripts/workflows/send_wip_emails_scheduled.py --all-groups
```

### Via Batch File (Windows)
```cmd
# Run as scheduled task
C:\NextGenProjects\ExcedeBackend\scripts\batch\send_wip_teegardin.bat
```

## Data Flow

```
1. WIPService.fetch_open_orders_summary()
   └─> ServiceOrdersService.list_open_orders()
       └─> ExcedeGateway.search_service_order_headers(where="Posted eq 0")
           └─> ExcedeClient.dispatch() → Excede API

2. Transform to DataFrame (pandas)

3. Generate statistics per branch

4. PDFGenerator.generate_pdfs_for_branches()
   └─> Creates individual PDF files per branch

5. EmailService.send_wip_reports()
   └─> SMTP delivery with attachments
```

## Testing

Test the setup:
```bash
python scripts/testing/test_wip_setup.py
```

## Notes for Reproduction with New SDK

When reproducing this with a new SDK:

1. **Replace Excede SDK calls** in:
   - `ExcedeGateway.search_service_order_headers()`
   - Authentication/token management
   - Model classes (SVSLS, etc.)

2. **Key query**: `where="Posted eq 0"` fetches all open (non-posted) service orders

3. **Critical fields** from service orders:
   - `Id` (order ID)
   - `BrnId` (branch)
   - `Posted` (0 = open, 1 = posted/closed)
   - `Estimate` (filter these out)
   - `DateOpen`, `DateInvoice`
   - `AmtLabor`, `AmtParts`, `AmtSubtotal`
   - `HrsActual`, `HrsFlat`
   - Customer/Vehicle info

4. **Performance consideration**: `fetch_all=True` with pagination can fetch thousands of records. Ensure timeout is adequate.
