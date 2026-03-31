# Batch RO (Repair Order) Upload System Package

This package contains all the code and configuration for automatically synchronizing Excede invoices with AutoIntegrate (Fleetio).

## Contents

### Core Services
- `services/batch_ro_orchestrator.py` - Main orchestration logic for batch RO sync
- `services/autointegrate_service.py` - AutoIntegrate (Fleetio) API operations
- `services/statement_service.py` - Excede invoice/statement queries
- `services/job_manager.py` - Background job tracking and logging

### API Endpoints
- `api/batch_ro.py` - REST API endpoints for batch RO operations

### Infrastructure
- `infrastructure/autointegrate_client.py` - AutoIntegrate HTTP client wrapper
- `infrastructure/excede_client.py` - Excede API gateway (wraps SDK)

### Schemas & Configuration
- `schemas/batch_ro.py` - Pydantic models for batch RO data
- `core/batch_ro_config_loader.py` - Configuration loader
- `core/customer_whitelist.py` - Customer whitelist management
- `core/customer_fee_config.py` - Per-customer fee configuration

### Configuration Files
- `config/batch_ro_config.json` - Default configuration (fleet_id, fees, item types, etc.)
- `config/customer_whitelist.json` - List of customers enabled for AutoIntegrate sync

## System Overview

### Purpose
Automatically synchronize Excede invoices (closed service orders) with AutoIntegrate (Fleetio) to eliminate manual data entry.

### Data Flow
```
1. Excede (Source of Truth)
   └─> Query closed invoices for customer
   └─> Get invoice details (items, labor, parts, fees)

2. AutoIntegrate (Destination)
   └─> Check if invoice already exists
   └─> Upload missing invoices
   └─> Cancel duplicate/orphaned repair orders

3. Reconciliation
   ├─> Match Excede invoices to AI repair orders
   ├─> Identify invoices to upload
   ├─> Identify duplicate ROs to cancel
   └─> Execute actions (upload/cancel)
```

### Key Features

1. **Customer Whitelist** - Only sync customers who use AutoIntegrate for invoicing
2. **Fee Calculation** - Automatically calculate and add payment processing fees
3. **Item Categorization** - Map Excede item types to AutoIntegrate service categories
4. **Duplicate Detection** - Find and cancel duplicate/orphaned repair orders
5. **Background Jobs** - Long-running syncs tracked with job IDs
6. **Dry Run Mode** - Preview changes without making actual modifications

## Environment Variables

```bash
# === Excede Configuration ===
EXCEDE_BASE_URL=https://xxxxx.procedesoftware.com/ExcedeAPI
EXCEDE_CLIENT_ID=...
EXCEDE_SUBJECT=...
EXCEDE_PASSWORD=...
EXCEDE_REQUEST_TIMEOUT=120

# === AutoIntegrate Configuration ===
AI_USERNAME=your.username
AI_PASSWORD=your_password
AI_FLEET_ID=12
AI_API_BASE=https://api.autointegrate.com
```

## Configuration Files

### batch_ro_config.json
```json
{
  "fleet_id": 12,
  "contact_name": "Josh Vanderlaan",
  "phone": "616-997-0022",
  "phone_ext": "1210",
  "submit_to_fleet": true,
  "add_payment_fee": true,
  "payment_fee_rate": 0.0435,
  "include_tax_in_fee": true,
  "ai_transaction_fee": 0.95,
  "itmtyp_labor": [590, 595],
  "itmtyp_part": [591, 597, 598],
  "itmtyp_fee": [594],
  "default_service_code_id": 4837,
  "labor_rate": 140.0,
  "cause_id": 6,
  "correction_id": 19
}
```

### customer_whitelist.json
```json
{
  "enabled_customers": ["C001", "C002", "C003"],
  "customer_client_map": {
    "C001": "12345",
    "C002": "12346",
    "C003": "12347"
  }
}
```

## Core Functionality

### 1. Batch RO Orchestrator (`services/batch_ro_orchestrator.py`)

Main workflow orchestration:

```python
orchestrator.sync_customers(
    customer_ids=["C001", "C002"],
    config=batch_ro_config,
    job_id="job_123",
    dry_run=False
)
```

**Steps:**
1. Loop through each customer
2. Check if customer is whitelisted
3. Reconcile invoices (Excede vs AutoIntegrate)
4. Upload missing invoices
5. Cancel duplicate repair orders
6. Track progress in job manager

### 2. AutoIntegrate Service (`services/autointegrate_service.py`)

AutoIntegrate API operations:

```python
# List all repair orders
ros = ai_service.list_repair_orders(fleet_id=12, page_size=100)

# Create new repair order
ro = ai_service.create_repair_order(
    fleet_id=12,
    vehicle_id=12345,
    invoice_data={...},
    config=config
)

# Cancel repair order
ai_service.cancel_repair_order(ro_id=67890)
```

**Key Features:**
- Vehicle lookup by VIN (last 8 digits)
- Line item creation (labor, parts, fees)
- Fee calculation and addition
- Item categorization by type

### 3. Statement Service (`services/statement_service.py`)

Excede invoice/statement queries:

```python
# Get invoices owed by customer
invoices = statement_service.get_invoices_owed(
    customer_id="C001",
    include_paid=False,
    limit=100
)

# Get invoice detail
details = statement_service.get_invoice_details(invoice_id="RA170002235:01")
```

### 4. Job Manager (`services/job_manager.py`)

Background job tracking:

```python
# Create job
job_id = job_manager.create(
    type=JobType.SYNC_CUSTOMERS,
    total_items=10,
    metadata={"customer_ids": ["C001", "C002"]}
)

# Update progress
job_manager.update_progress(job_id, processed=5)

# Log message
job_manager.log(job_id, "INFO", "Processing customer C001")

# Complete job
job_manager.complete(job_id, result={...})
```

## API Endpoints

### Customer Whitelist

```bash
# Get whitelist
GET /api/v1/batch-ro/whitelist

# Reload whitelist from disk
POST /api/v1/batch-ro/whitelist/reload

# Populate whitelist from AutoIntegrate
POST /api/v1/batch-ro/whitelist/populate-from-ai?fleet_id=12
```

### Invoice Operations

```bash
# Get customer invoices
GET /api/v1/batch-ro/customers/{customer_id}/invoices

# Reconcile customer (preview sync)
GET /api/v1/batch-ro/customers/{customer_id}/reconcile

# Upload invoices
POST /api/v1/batch-ro/upload-invoices
Body: {
  "customer_id": "C001",
  "invoice_ids": ["RA170002235:01"],
  "config": {...},
  "dry_run": true
}

# Cancel repair orders
POST /api/v1/batch-ro/cancel-ros
Body: {
  "customer_id": "C001",
  "ro_ids": [12345, 67890],
  "dry_run": true
}
```

### Batch Sync

```bash
# Sync multiple customers
POST /api/v1/batch-ro/sync-customers
Body: {
  "customer_ids": ["C001", "C002"],
  "config": {...},
  "dry_run": false
}

# Returns job_id for tracking

# Get job status
GET /api/v1/batch-ro/jobs/{job_id}

# Get job logs
GET /api/v1/batch-ro/jobs/{job_id}/logs
```

## Dependencies

### External Services
- **Excede API** - Source of invoice data
- **AutoIntegrate API** - Destination for repair orders

### Python Packages
```python
fastapi>=0.100.0
httpx>=0.24.0  # HTTP client
pydantic>=2.0.0
pydantic-settings>=2.0.0
python-dotenv>=1.0.0
```

### Internal Dependencies
- `app.infrastructure.excede_client.ExcedeGateway` - Excede API wrapper
- `app.mappers.service_orders` - Data transformation
- `app.schemas.service_orders` - Pydantic models

## Key SDK Requirements

### Excede API Queries

The batch RO system needs these Excede operations:

#### 1. Get Invoices Owed (Closed Orders)
```python
# Query closed, posted, non-estimate orders for customer
where = f'CusId eq "{customer_id}" and Posted eq 1 and Estimate eq 0'
invoices = excede.search_service_order_headers(where, limit=500)
```

**Required fields:**
- `Id` - Invoice ID
- `InvoiceSlsId` - Full invoice ID with sequence
- `CusId` - Customer ID
- `UntId` - Vehicle unit ID
- `Posted` - 1 = posted/closed
- `Estimate` - 0 = real invoice
- `DateInvoice` - Invoice date
- `DteSlsOrder` - Order date
- `AmtInvoice` - Total invoice amount
- `AmtLabor`, `AmtParts` - Line item totals
- `Vin` - Vehicle VIN

#### 2. Get Invoice Line Items
```python
# Get operations and items for an invoice
ops = excede.search_service_order_operations(where=f'SlsId eq "{invoice_id}"')
items = excede.search_service_order_items(where=f'SlsId eq "{invoice_id}"')
```

**Required operation fields:**
- `SlsId` - Invoice ID
- `OpsId` - Operation ID
- `Complaint` - Customer complaint
- `Cause` - Cause description
- `Correction` - Correction description

**Required item fields:**
- `SlsId` - Invoice ID
- `OpsId` - Operation ID
- `ItmTyp` - Item type code (labor/part/fee)
- `ItmId` - Item ID
- `Des` - Description
- `Qty` - Quantity
- `Price` - Unit price
- `PriceExt` - Extended price
- `ItmCost` - Item cost

#### 3. Get Customer Details
```python
customer = excede.get_customer_by_id(customer_id)
```

**Required fields:**
- `Id` - Customer ID
- `Name` - Customer name

### AutoIntegrate API Operations

#### 1. List Repair Orders
```http
GET /RepairOrders?fleetId={fleet_id}&clientId={client_id}&pageSize={size}&page={page}
```

#### 2. Create Repair Order
```http
POST /RepairOrders
Content-Type: application/json

{
  "fleetId": 12,
  "vehicleId": 12345,
  "clientId": "67890",
  "serviceDate": "2026-03-23T10:00:00.000Z",
  "contactName": "Josh Vanderlaan",
  "phone": "616-997-0022",
  "phoneExt": "1210",
  "submitToFleet": true,
  "externalInvoiceNumber": "RA170002235:01",
  "lineItems": [...]
}
```

#### 3. Cancel Repair Order
```http
DELETE /RepairOrders/{ro_id}
```

## Usage Examples

### Via API

```bash
# 1. Preview sync for one customer (dry run)
curl -X GET "http://localhost:8000/api/v1/batch-ro/customers/C001/reconcile" \
  -H "X-API-Key: your-api-key"

# 2. Sync multiple customers (actual execution)
curl -X POST "http://localhost:8000/api/v1/batch-ro/sync-customers" \
  -H "X-API-Key: your-api-key" \
  -H "Content-Type: application/json" \
  -d '{
    "customer_ids": ["C001", "C002"],
    "dry_run": false
  }'

# Returns: {"job_id": "job_abc123"}

# 3. Check job status
curl -X GET "http://localhost:8000/api/v1/batch-ro/jobs/job_abc123" \
  -H "X-API-Key: your-api-key"
```

### Via Python

```python
from app.services.batch_ro_orchestrator import BatchROOrchestrator

# Sync customers
result = orchestrator.sync_customers(
    customer_ids=["C001", "C002"],
    config=config,
    job_id="job_123",
    dry_run=False
)

# Result includes:
# - List of customer reconciliations
# - Summary (uploaded, cancelled, errors)
```

## Testing

```bash
# Test Excede connection
python -c "from infrastructure.excede_client import ExcedeGateway; gw = ExcedeGateway(...); print(gw.search_branches())"

# Test AutoIntegrate connection
python -c "from infrastructure.autointegrate_client import AutoIntegrateClient; client = AutoIntegrateClient(); resp = client.request('GET', '/RepairOrders?fleetId=12&pageSize=1'); print(resp.status_code)"

# Dry run sync
curl -X POST "http://localhost:8000/api/v1/batch-ro/sync-customers" \
  -d '{"customer_ids": ["C001"], "dry_run": true}'
```

## Common Issues

### Issue: Customer Not Syncing
**Cause:** Customer not in whitelist
**Solution:** Add customer to `customer_whitelist.json` and reload:
```bash
curl -X POST "http://localhost:8000/api/v1/batch-ro/whitelist/reload"
```

### Issue: Duplicate Repair Orders
**Cause:** Manual uploads or failed previous syncs
**Solution:** Use cancel duplicates endpoint to clean up

### Issue: Fee Calculation Wrong
**Cause:** Incorrect payment_fee_rate or include_tax_in_fee setting
**Solution:** Update `batch_ro_config.json` and restart

### Issue: Vehicle Not Found in AutoIntegrate
**Cause:** VIN mismatch or vehicle not in AutoIntegrate
**Solution:** Manually add vehicle to AutoIntegrate first

## Performance Notes

- Typical sync time: 2-5 seconds per customer
- Large customers (50+ invoices): 10-30 seconds
- AutoIntegrate API rate limit: ~100 requests/minute
- Use background jobs for syncing multiple customers

## Notes for Reproduction with New SDK

### Primary Integration Points

1. **ExcedeGateway** (`infrastructure/excede_client.py`)
   - Replace SDK calls in `search_service_order_headers()`
   - Replace SDK calls in `search_service_order_items()`
   - Replace SDK calls in `search_service_order_operations()`
   - Replace SDK calls in `get_customer_by_id()`

2. **StatementService** (`services/statement_service.py`)
   - Relies on ExcedeGateway - no direct SDK calls
   - May need model updates if SDK models change

3. **AutoIntegrateClient** (`infrastructure/autointegrate_client.py`)
   - Independent HTTP client - no Excede SDK dependency
   - Uses httpx for HTTP requests

### Critical Queries

1. **Get closed invoices for customer:**
   ```python
   where = f'CusId eq "{customer_id}" and Posted eq 1 and Estimate eq 0'
   ```

2. **Get invoice line items:**
   ```python
   where = f'SlsId eq "{invoice_id}"'
   ```

3. **Get operations for invoice:**
   ```python
   where = f'SlsId eq "{invoice_id}"'
   ```
