# WIP Package Dependencies

## File Structure
```
wip_package/
├── README.md                           # Main documentation
├── DEPENDENCIES.md                     # This file
├── api/
│   ├── wip.py                         # REST API endpoints
│   └── wip_page.py                    # Dashboard page endpoint
├── services/
│   ├── wip_service.py                 # Main WIP logic
│   ├── email_service.py               # Email sending
│   ├── pdf_generator.py               # PDF generation
│   ├── service_orders_service.py      # Service order queries
│   └── meta_service.py                # Metadata (branches, employees)
├── infrastructure/
│   └── excede_client.py               # ExcedeGateway (wraps SDK)
├── mappers/
│   └── service_orders.py              # DTO transformations
├── schemas/
│   └── service_orders.py              # Pydantic models
├── core/
│   ├── config.py                      # Settings/environment
│   └── security.py                    # API key validation
├── scripts/
│   ├── workflows/
│   │   ├── send_wip_emails.py        # Simple email sender
│   │   └── send_wip_emails_scheduled.py  # Multi-group sender
│   └── batch/
│       ├── send_wip_teegardin.bat
│       ├── send_wip_morning_mass.bat
│       ├── send_wip_weekly_monday.bat
│       └── send_wip_weekly_thursday.bat
├── config/
│   ├── branch_emails.json             # Simple email mapping
│   └── branch_emails_scheduled.json   # Time-based groups
└── templates/
    └── dwip.html                      # Dashboard HTML template
```

## External Dependencies (from requirements.txt)

```python
# Web Framework
fastapi>=0.100.0
uvicorn[standard]>=0.23.0

# Data Processing
pandas>=2.0.0
python-dateutil>=2.8.0

# PDF Generation
reportlab>=4.0.0

# Email
aiosmtplib>=3.0.0  # or use smtplib (stdlib)

# HTTP Client (for SDK)
httpx>=0.24.0

# Configuration
pydantic>=2.0.0
pydantic-settings>=2.0.0
python-dotenv>=1.0.0

# Excel support (if generating Excel reports)
openpyxl>=3.1.0
```

## Internal Dependencies (Need to be replaced with new SDK)

### 1. Excede SDK (`excede_sdk/`)
**Current implementation uses:**
- `excede_sdk.client.ExcedeClient` - Main client
- `excede_sdk.config.Settings` - Configuration
- `excede_sdk.excede_api_client.models.*` - Data models (SVSLS, COBRN, etc.)
- `excede_sdk.excede_api_client.types.Unset` - Sentinel type

**Key models used:**
- `SVSLS` - Service order header
- `SVSLSITM` - Service order items
- `SVSLSOPS` - Service order operations
- `COBRN` - Branches
- `COEMP` - Employees
- `COLOOKUP` - Lookup tables (statuses, etc.)
- `VHVIN` - Vehicles
- `COCUS` - Customers

### 2. ExcedeGateway (`infrastructure/excede_client.py`)
Wraps the SDK and provides high-level methods:
- `search_service_order_headers(where, limit, fetch_all, ...)`
- `search_service_order_items(where, ...)`
- `search_branches(where, ...)`
- `get_employee_name(emp_id)`
- `get_status_label(status_code)`
- `get_lookup_table(lookup_name)`

**This is the main integration point with your new SDK.**

## Critical SDK Requirements

For WIP reports to work, your new SDK must support:

### 1. Service Order Header Search
```python
# Query: Get all open (non-posted) service orders
where = "Posted eq 0"
# Optional: filter by branch
where = "Posted eq 0 and BrnId eq '140'"

# Must support pagination for large datasets
results = client.search_service_orders(
    where=where,
    limit=200,
    skip=0,
    order_by="DateOpen desc"
)
```

**Required fields in results:**
- `Id` - Order ID (e.g., "RA170002235")
- `BrnId` - Branch ID
- `Posted` - 0 = open, 1 = closed
- `Estimate` - 0 = real order, 1 = estimate (exclude)
- `DateOpen` - When order was opened
- `DateInvoice` - Invoice date (should be null for open orders)
- `AmtLabor` - Labor amount
- `AmtParts` - Parts amount
- `AmtSubtotal` - Subtotal
- `HrsActual` - Actual hours
- `HrsFlat` - Flat rate hours
- `CusId` - Customer ID
- `UntId` - Vehicle unit ID
- `EmpIdWriter` - Writer employee ID
- `Status` - Status code

### 2. Branch Lookup
```python
# Get all branches or specific branch
branches = client.search_branches(where="")
```

**Required fields:**
- `Id` - Branch ID
- `Name` - Branch name

### 3. Employee Lookup
```python
# Get employee by ID
employee = client.get_employee(emp_id="EMP001")
```

**Required fields:**
- `Id` - Employee ID
- `Name` or `NameFirst`/`NameLast`

### 4. Status Lookup
```python
# Get status labels from COLOOKUP table
statuses = client.search_company_lookup(where='Name eq "SO_STATUS"')
```

**Required fields:**
- `Id` - Status code (numeric)
- `Name` - Lookup table name
- `Des1` - Description/label

### 5. Authentication & Timeout
```python
# Must support configurable timeout (critical for WIP!)
client = ExcedeClient(
    base_url="https://...",
    credentials=...,
    timeout=120.0  # seconds
)
```

## Environment Variables Reference

```bash
# === Excede SDK Configuration ===
EXCEDE_BASE_URL=https://10335.procedesoftware.com/ExcedeAPI
EXCEDE_CLIENT_ID=...
EXCEDE_TENANT_ID=
EXCEDE_BRANCH_ID=101
EXCEDE_SUBJECT_TYPE=Employee
EXCEDE_SUBJECT=APIAPPS
EXCEDE_PASSWORD=...
EXCEDE_ALTERNATE_SUBJECT=APIAPPS
EXCEDE_VERIFY_SSL=true
EXCEDE_REQUEST_TIMEOUT=120  # ⚠️ CRITICAL: Must be high for WIP!

# === Email Configuration ===
API_SMTP_HOST=smtp.office365.com
API_SMTP_PORT=587
API_SMTP_USER=...
API_SMTP_PASSWORD=...
API_SMTP_TLS=true

# === WIP Report Settings ===
API_WIP_SENDER_NAME=WIP Reports
API_WIP_SUBJECT_TEMPLATE=Branch {brn} Work-in-Progress
API_WIP_BODY_TEMPLATE=Hello,\n\nAttached is the latest WIP PDF for branch {brn}.\n\nRegards
API_WIP_PREPARED_BY=Josh Vanderlaan

# === API Configuration ===
API_API_KEY=your-secure-api-key-change-me-123456
API_CORS_ORIGINS=["*"]
```

## Key Integration Points for New SDK

### 1. Replace in `infrastructure/excede_client.py`
Replace all SDK client calls in `ExcedeGateway` class:
- Line ~63: `search_service_order_headers()`
- Line ~260-388: Pagination logic
- Line ~498-566: `search_branches()`
- Line ~56-86: `get_employee()`

### 2. Update Models in `mappers/service_orders.py`
Replace SDK model imports:
```python
# OLD:
from excede_sdk.excede_api_client.models.svsls import SVSLS
# NEW:
from your_new_sdk.models import ServiceOrderHeader
```

### 3. Update `schemas/service_orders.py`
Ensure Pydantic models match new SDK model structure.

### 4. Test Timeout Fix
Ensure new SDK properly uses `EXCEDE_REQUEST_TIMEOUT` from environment.

## Testing Checklist

- [ ] Can authenticate and get token
- [ ] Can query open orders: `where="Posted eq 0"`
- [ ] Can handle pagination (fetch_all=True)
- [ ] Timeout works (doesn't fail at 20s)
- [ ] Can get branch metadata
- [ ] Can get employee names
- [ ] Can generate PDF reports
- [ ] Can send emails via SMTP
- [ ] Batch scripts run successfully

## Common Issues

1. **Timeout too low**: Set `EXCEDE_REQUEST_TIMEOUT=120` or higher
2. **Wrong env var name**: Use `EXCEDE_REQUEST_TIMEOUT` not `EXCEDE_REQUEST_TIMEOUT_SECONDS`
3. **Import path wrong**: Scripts need `sys.path.insert(0, str(Path(__file__).parent.parent.parent))`
4. **Slow queries**: Consider querying per-branch instead of all branches at once
