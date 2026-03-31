# Batch RO Package Quick Start Guide

## For a Coding Agent to Reproduce with New SDK

### Step 1: Understand the Business Logic

**Problem:** Manual data entry of closed Excede invoices into AutoIntegrate (Fleetio) is time-consuming and error-prone.

**Solution:** Automatically sync closed Excede invoices to AutoIntegrate as repair orders.

### Step 2: Data Flow Overview

```
┌─────────────────────────────────────────────────────────────────┐
│ 1. Query Excede for Closed Invoices                            │
│    WHERE: CusId eq "C001" and Posted eq 1 and Estimate eq 0   │
│    RETURNS: List of invoices with totals                       │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│ 2. Get Invoice Line Items from Excede                          │
│    - Operations (complaints, cause, correction)                │
│    - Items (parts, labor, fees with qty/price)                 │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│ 3. Check AutoIntegrate for Existing ROs                        │
│    - List repair orders for customer                           │
│    - Match by external invoice number                          │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│ 4. Reconcile & Execute Actions                                 │
│    - Upload: Excede invoices not in AutoIntegrate             │
│    - Cancel: AutoIntegrate ROs not in Excede (orphans)        │
└─────────────────────────────────────────────────────────────────┘
```

### Step 3: Critical Excede SDK Queries

#### Query 1: Get Closed Invoices for Customer

```python
# Get all closed (posted) invoices for a customer
where = f'CusId eq "{customer_id}" and Posted eq 1 and Estimate eq 0'
invoices = sdk.search_service_order_headers(
    where=where,
    limit=500,
    order_by="DateInvoice desc"
)
```

**Expected Response:**
```json
{
  "Items": [
    {
      "Id": "RA170002235",
      "InvoiceSlsId": "RA170002235:01",
      "CusId": "C001",
      "UntId": "U12345",
      "Vin": "1HGBH41JXMN109186",
      "Posted": 1,
      "Estimate": 0,
      "DateInvoice": "2026-03-20T00:00:00",
      "DteSlsOrder": "2026-03-19T08:30:00",
      "AmtInvoice": 575.50,
      "AmtLabor": 450.00,
      "AmtParts": 125.50,
      "AmtTax": 45.00
    }
  ]
}
```

#### Query 2: Get Invoice Line Items

```python
# Get line items for a specific invoice
invoice_id = "RA170002235:01"
items = sdk.search_service_order_items(
    where=f'SlsId eq "{invoice_id}"',
    limit=100
)
```

**Expected Response:**
```json
{
  "Items": [
    {
      "SlsId": "RA170002235:01",
      "OpsId": "001",
      "ItmId": "LABOR001",
      "ItmTyp": 590,
      "Des": "Diagnostic Labor",
      "Qty": 3.5,
      "Price": 140.00,
      "PriceExt": 490.00,
      "ItmCost": 0.00
    },
    {
      "SlsId": "RA170002235:01",
      "OpsId": "001",
      "ItmId": "PART123",
      "ItmTyp": 591,
      "Des": "Oil Filter",
      "Qty": 1.0,
      "Price": 15.50,
      "PriceExt": 15.50,
      "ItmCost": 8.25
    }
  ]
}
```

#### Query 3: Get Invoice Operations

```python
# Get operations (complaints/cause/correction) for invoice
ops = sdk.search_service_order_operations(
    where=f'SlsId eq "{invoice_id}"',
    limit=50
)
```

**Expected Response:**
```json
{
  "Items": [
    {
      "SlsId": "RA170002235:01",
      "OpsId": "001",
      "Complaint": "Check engine light on",
      "Cause": "Faulty oxygen sensor",
      "Correction": "Replaced O2 sensor, cleared codes"
    }
  ]
}
```

### Step 4: Item Type Categorization

The system categorizes Excede items by `ItmTyp` field:

```python
# From batch_ro_config.json
{
  "itmtyp_labor": [590, 595],    # Labor items
  "itmtyp_part": [591, 597, 598], # Parts
  "itmtyp_fee": [594]             # Fees
}
```

**Usage:**
```python
def categorize_item(item, config):
    item_type = item.get("ItmTyp")

    if item_type in config.itmtyp_labor:
        return "labor"
    elif item_type in config.itmtyp_part:
        return "part"
    elif item_type in config.itmtyp_fee:
        return "fee"
    else:
        return "misc"
```

### Step 5: Fee Calculation

The system adds payment processing fees to invoices:

```python
def calculate_payment_fee(invoice_total, tax_amount, config):
    """
    Calculate payment processing fee.

    Args:
        invoice_total: Total invoice amount
        tax_amount: Tax amount (if include_tax_in_fee is True)
        config: BatchROConfig

    Returns:
        Fee amount
    """
    if not config.add_payment_fee:
        return 0.0

    base_amount = invoice_total
    if config.include_tax_in_fee:
        base_amount += tax_amount

    # Apply percentage fee
    fee = base_amount * config.payment_fee_rate

    # Add flat transaction fee
    fee += config.ai_transaction_fee

    return round(fee, 2)

# Example:
# invoice_total = $575.50
# tax_amount = $45.00
# payment_fee_rate = 0.0435 (4.35%)
# ai_transaction_fee = $0.95
# include_tax_in_fee = True
#
# fee = ($575.50 + $45.00) * 0.0435 + $0.95
#     = $620.50 * 0.0435 + $0.95
#     = $26.99 + $0.95
#     = $27.94
```

### Step 6: AutoIntegrate Integration

#### Create Repair Order

```python
# 1. Look up vehicle by VIN (last 8 digits)
vin_last8 = vin[-8:] if len(vin) >= 8 else vin
vehicle = ai_client.request(
    "GET",
    f"/Vehicles?fleetId={fleet_id}&vin={vin_last8}"
)

# 2. Build line items
line_items = []
for item in excede_items:
    category = categorize_item(item, config)
    line_item = {
        "description": item["Des"],
        "quantity": int(item["Qty"]),
        "unitPrice": round(item["Price"], 2),
        "serviceCodeId": get_service_code_id(category, config),
        "categoryType": get_category_type(category)
    }
    line_items.append(line_item)

# 3. Add payment fee if configured
if config.add_payment_fee:
    fee = calculate_payment_fee(invoice_total, tax_amount, config)
    line_items.append({
        "description": "Payment Processing Fee",
        "quantity": 1,
        "unitPrice": fee,
        "serviceCodeId": config.default_service_code_id,
        "categoryType": "Fee"
    })

# 4. Create repair order
ro_data = {
    "fleetId": config.fleet_id,
    "vehicleId": vehicle["id"],
    "clientId": customer_client_map[customer_id],
    "serviceDate": invoice_date_iso,
    "contactName": config.contact_name,
    "phone": config.phone,
    "phoneExt": config.phone_ext,
    "submitToFleet": config.submit_to_fleet,
    "externalInvoiceNumber": invoice_id,
    "lineItems": line_items
}

response = ai_client.request("POST", "/RepairOrders", json=ro_data)
```

### Step 7: Replace SDK in Code

#### In `infrastructure/excede_client.py`

```python
# FIND: search_service_order_headers()
# REPLACE SDK calls with your new SDK

# OLD:
result = self._client.dispatch(
    "excede_sdk.excede_api_client.api.service_order.post_api_search_service_order_header",
    body=criteria,
)

# NEW:
result = your_new_sdk.service_orders.search_headers(
    where=where,
    order_by=order_by,
    limit=limit,
    skip=skip
)
```

#### In `services/statement_service.py`

Update imports:
```python
# OLD:
from excede_sdk.excede_api_client.models.svsls import SVSLS
from excede_sdk.excede_api_client.types import Unset

# NEW:
from your_new_sdk.models import ServiceOrderHeader
from your_new_sdk.types import Unset
```

### Step 8: Customer Whitelist

Only customers in the whitelist are synced:

**customer_whitelist.json:**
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

**Usage:**
```python
# Check if customer is enabled
if customer_id in whitelist.enabled_customers:
    # Get AutoIntegrate client ID
    ai_client_id = whitelist.customer_client_map[customer_id]
    # Proceed with sync
```

### Step 9: Test Sequence

```bash
# 1. Test Excede queries
python -c "
from infrastructure.excede_client import ExcedeGateway
gw = ExcedeGateway(...)
invoices = gw.search_service_order_headers(
    where='CusId eq \"C001\" and Posted eq 1',
    limit=10
)
print(f'Found {len(invoices)} invoices')
"

# 2. Test AutoIntegrate connection
python -c "
from infrastructure.autointegrate_client import AutoIntegrateClient
client = AutoIntegrateClient()
resp = client.request('GET', '/RepairOrders?fleetId=12&pageSize=1')
print(f'Status: {resp.status_code}')
"

# 3. Test reconciliation (dry run)
curl -X GET "http://localhost:8000/api/v1/batch-ro/customers/C001/reconcile" \
  -H "X-API-Key: your-api-key"

# 4. Test actual sync (dry run)
curl -X POST "http://localhost:8000/api/v1/batch-ro/sync-customers" \
  -H "X-API-Key: your-api-key" \
  -H "Content-Type: application/json" \
  -d '{
    "customer_ids": ["C001"],
    "dry_run": true
  }'
```

### Step 10: Common Pitfalls

❌ **Wrong invoice query**
```python
# WRONG: Gets open orders, not closed invoices
where = "Posted eq 0"
```
✅ **Correct:**
```python
# RIGHT: Gets closed invoices
where = f'CusId eq "{customer_id}" and Posted eq 1 and Estimate eq 0'
```

❌ **Missing customer in whitelist**
```python
# Customer will be skipped silently
```
✅ **Correct:**
```python
# Add to customer_whitelist.json first
# Then reload: POST /api/v1/batch-ro/whitelist/reload
```

❌ **Fee calculation includes tax when it shouldn't**
```python
# Check config:
"include_tax_in_fee": false  # Don't include tax in fee base
```

❌ **Integer quantity issues**
```python
# AutoIntegrate requires integer quantities
qty = 3.5  # WRONG for AutoIntegrate API
```
✅ **Correct:**
```python
# If qty has decimals, multiply price and set qty to 1
if qty % 1 != 0:
    price = price * qty
    qty = 1
```

### Step 11: Key Files to Focus On

**Must understand:**
1. `services/batch_ro_orchestrator.py` - Main workflow orchestration
2. `services/autointegrate_service.py` - AutoIntegrate operations
3. `services/statement_service.py` - Excede invoice queries
4. `infrastructure/excede_client.py` - SDK integration point

**Supporting:**
5. `api/batch_ro.py` - REST API wrapper
6. `services/job_manager.py` - Background job tracking
7. `core/customer_whitelist.py` - Whitelist management

### Step 12: Success Criteria

✅ Can query closed Excede invoices for customer
✅ Can get invoice line items with details
✅ Can categorize items by type (labor/parts/fees)
✅ Can calculate payment processing fees correctly
✅ Can look up vehicles in AutoIntegrate by VIN
✅ Can create repair orders in AutoIntegrate
✅ Can cancel duplicate repair orders
✅ Can handle customer whitelist
✅ Dry run mode works (preview without changes)
✅ Background jobs track progress

### API Endpoints Reference

```bash
# Get customer invoices from Excede
GET /api/v1/batch-ro/customers/{customer_id}/invoices

# Preview reconciliation (what would sync)
GET /api/v1/batch-ro/customers/{customer_id}/reconcile

# Sync customers (actual execution)
POST /api/v1/batch-ro/sync-customers
Body: {
  "customer_ids": ["C001", "C002"],
  "dry_run": false
}

# Upload specific invoices
POST /api/v1/batch-ro/upload-invoices
Body: {
  "customer_id": "C001",
  "invoice_ids": ["RA170002235:01"],
  "dry_run": false
}

# Cancel repair orders
POST /api/v1/batch-ro/cancel-ros
Body: {
  "customer_id": "C001",
  "ro_ids": [12345, 67890],
  "dry_run": false
}

# Get job status
GET /api/v1/batch-ro/jobs/{job_id}

# Whitelist management
GET /api/v1/batch-ro/whitelist
POST /api/v1/batch-ro/whitelist/reload
```

### Need Help?

See these files:
- `README.md` - Full system documentation
- `DEPENDENCIES.md` - Detailed dependency tree (if created)
- Configuration examples in `config/` directory
