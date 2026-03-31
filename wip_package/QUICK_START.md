# WIP Package Quick Start Guide

## For a Coding Agent to Reproduce with New SDK

### Step 1: Understand the Data Flow

```
User Request
    ↓
API Endpoint (wip.py) or Script (send_wip_emails_scheduled.py)
    ↓
WIPService.fetch_open_orders_summary()
    ↓
ServiceOrdersService.list_open_orders()
    ↓
ExcedeGateway.search_service_order_headers(where="Posted eq 0", fetch_all=True)
    ↓
ExcedeClient.dispatch("...api.service_order.post_api_search_service_order_header", body=criteria)
    ↓
[NEW SDK GOES HERE] - HTTP POST to Excede API
    ↓
Transform Results → DataFrame → PDF → Email
```

### Step 2: Critical SDK Query

The most important query your new SDK must support:

```python
# Get all open (non-posted, non-estimate) service orders
criteria = {
    "where": "Posted eq 0 and Estimate eq 0",
    "order_by": "DateOpen desc",
    "limit": 200,
    "skip": 0
}

response = sdk.search_service_order_headers(criteria)
# Should return: { "TotalItems": N, "Items": [...], "Limit": 200, "Skip": 0 }
```

### Step 3: Required API Endpoint

```
POST https://10335.procedesoftware.com/ExcedeAPI/api/search/service_order_header
Content-Type: application/json
Authorization: Bearer <token>

Body:
{
  "Where": "Posted eq 0",
  "OrderBy": "DateOpen desc",
  "Limit": 200,
  "Skip": 0
}
```

### Step 4: Expected Response Structure

```json
{
  "TotalItems": 1234,
  "Limit": 200,
  "Skip": 0,
  "Items": [
    {
      "Id": "RA170002235",
      "BrnId": "170",
      "Posted": 0,
      "Estimate": 0,
      "DateOpen": "2026-03-20T08:30:00",
      "DateInvoice": null,
      "AmtLabor": 450.00,
      "AmtParts": 125.50,
      "AmtSubtotal": 575.50,
      "HrsActual": 3.5,
      "HrsFlat": 4.0,
      "CusId": "C12345",
      "UntId": "U98765",
      "EmpIdWriter": "EMP001",
      "Status": 100,
      "SlsTypId": "RO"
    },
    // ... more items
  ]
}
```

### Step 5: Replace SDK in `infrastructure/excede_client.py`

Find the `ExcedeGateway` class and replace these methods:

#### Method 1: `search_service_order_headers()` (Lines 260-388)
```python
# CURRENT:
result = self._client.dispatch(
    "excede_sdk.excede_api_client.api.service_order.post_api_search_service_order_header",
    body=criteria,
)

# REPLACE WITH YOUR NEW SDK:
result = your_new_sdk.service_orders.search_headers(
    where=where,
    order_by=order_by,
    limit=limit,
    skip=skip
)
```

#### Method 2: `search_branches()` (Lines 498-566)
```python
# CURRENT:
result = self._client.dispatch(
    "excede_sdk.excede_api_client.api.branch.post_api_search_branch",
    body=criteria,
)

# REPLACE WITH YOUR NEW SDK:
result = your_new_sdk.branches.search(where=where, limit=limit)
```

#### Method 3: `get_employee()` (Lines 56-86)
```python
# CURRENT:
result = self._client.dispatch(
    "excede_sdk.excede_api_client.api.employee.get_api_employee_emp_id",
    emp_id=emp_id,
)

# REPLACE WITH YOUR NEW SDK:
result = your_new_sdk.employees.get(emp_id)
```

### Step 6: Update Model Imports

In `mappers/service_orders.py` and `schemas/service_orders.py`:

```python
# CURRENT:
from excede_sdk.excede_api_client.models.svsls import SVSLS
from excede_sdk.excede_api_client.types import Unset

# REPLACE WITH:
from your_new_sdk.models import ServiceOrderHeader
from your_new_sdk.types import Unset
```

### Step 7: Handle Pagination

The WIP system uses `fetch_all=True` to get all records via pagination:

```python
def search_with_pagination(where, limit=200):
    all_results = []
    skip = 0

    while True:
        page = sdk.search_headers(where=where, limit=limit, skip=skip)
        items = page["Items"] or []

        if not items:
            break

        all_results.extend(items)
        skip += limit

    return all_results
```

### Step 8: Critical Configuration

Ensure your new SDK reads this environment variable:

```python
# In your SDK's config:
class SDKSettings:
    request_timeout: float = 120.0  # Default

    # Reads from EXCEDE_REQUEST_TIMEOUT (NOT EXCEDE_REQUEST_TIMEOUT_SECONDS!)
```

### Step 9: Test Sequence

```bash
# 1. Test SDK authentication
python -c "from your_new_sdk import Client; c = Client(); print(c.get_token())"

# 2. Test simple query
python -c "from your_new_sdk import Client; c = Client(); r = c.search_headers('Posted eq 0', limit=10); print(len(r))"

# 3. Test WIP service
python -c "from wip_package.services.wip_service import WIPService; ...; rows = wip.fetch_open_orders_summary(limit=10); print(len(rows))"

# 4. Test full script
python wip_package/scripts/workflows/send_wip_emails_scheduled.py --group daily_teegardin --dry-run
```

### Step 10: Common Pitfalls

❌ **Wrong timeout variable name**
```bash
EXCEDE_REQUEST_TIMEOUT_SECONDS=120  # WRONG!
```
✅ **Correct:**
```bash
EXCEDE_REQUEST_TIMEOUT=120  # RIGHT!
```

❌ **Forgot pagination**
```python
# This only gets first 200 records!
result = sdk.search(where="Posted eq 0", limit=200)
```
✅ **Correct:**
```python
# Gets ALL records via pagination
result = sdk.search(where="Posted eq 0", limit=200, fetch_all=True)
```

❌ **Wrong import path in scripts**
```python
sys.path.insert(0, str(Path(__file__).parent))  # WRONG!
```
✅ **Correct:**
```python
sys.path.insert(0, str(Path(__file__).parent.parent.parent))  # RIGHT!
```

### Step 11: Verify It Works

```bash
# Should complete without timeout errors:
cd C:/NextGenProjects/ExcedeBackend
.venv\Scripts\python.exe scripts\workflows\send_wip_emails_scheduled.py --group daily_teegardin --dry-run

# Expected output:
# [HH:MM:SS] Starting WIP scheduled send...
# [HH:MM:SS] Processing group: daily_teegardin
# [HH:MM:SS] Group 'daily_teegardin': Teegardin's Early Bird Summary
# [HH:MM:SS] Processing branches: 120, 130, 140, 170, 190, 199
# [HH:MM:SS] Fetched 1234 open orders
# [HH:MM:SS] Generated 6 PDFs
# [HH:MM:SS] DRY RUN: Would send emails...
# [HH:MM:SS] Complete!
```

### Files to Focus On

**Must understand:**
1. `services/wip_service.py` - Core business logic
2. `infrastructure/excede_client.py` - SDK integration layer
3. `services/service_orders_service.py` - Data access

**Can mostly ignore:**
4. `api/wip.py` - Just wraps WIPService for REST
5. `services/email_service.py` - Standard SMTP
6. `services/pdf_generator.py` - ReportLab PDF generation

### Success Criteria

✅ Can authenticate with Excede API
✅ Can query open service orders (Posted eq 0)
✅ Can handle pagination (fetch_all=True)
✅ Timeout is configurable and works (120+ seconds)
✅ Can transform results to DataFrame
✅ Can generate PDF reports
✅ Can send emails with attachments
✅ Batch scripts run successfully

### Need Help?

See these files:
- `README.md` - Full system documentation
- `DEPENDENCIES.md` - Detailed dependency tree
- `ISSUES_SOLVED.md` - Problems we encountered and how we fixed them
