# Batch RO Package Dependencies

## File Structure
```
batch_ro_package/
├── README.md                              # Main documentation
├── QUICK_START.md                         # Step-by-step reproduction guide
├── DEPENDENCIES.md                        # This file
├── api/
│   └── batch_ro.py                       # REST API endpoints
├── services/
│   ├── batch_ro_orchestrator.py          # Main orchestration logic
│   ├── autointegrate_service.py          # AutoIntegrate operations
│   ├── statement_service.py              # Excede invoice queries
│   └── job_manager.py                    # Background job tracking
├── infrastructure/
│   ├── excede_client.py                  # ExcedeGateway (SDK wrapper)
│   └── autointegrate_client.py           # AutoIntegrate HTTP client
├── schemas/
│   └── batch_ro.py                       # Pydantic data models
├── core/
│   ├── batch_ro_config_loader.py         # Configuration loader
│   ├── customer_whitelist.py             # Whitelist manager
│   └── customer_fee_config.py            # Per-customer fee config
├── config/
│   ├── batch_ro_config.json              # Default configuration
│   └── customer_whitelist.json           # Enabled customers list
└── scripts/
    └── (future batch scripts)
```

## External Dependencies

### Python Packages
```python
# Web Framework
fastapi>=0.100.0
uvicorn[standard]>=0.23.0

# HTTP Client
httpx>=0.24.0  # Used by AutoIntegrate client

# Data Validation
pydantic>=2.0.0
pydantic-settings>=2.0.0

# Configuration
python-dotenv>=1.0.0

# Date/Time
python-dateutil>=2.8.0
```

### External Services

#### Excede API
- **Purpose**: Source of invoice data (closed service orders)
- **Base URL**: `https://{tenant}.procedesoftware.com/ExcedeAPI`
- **Authentication**: OAuth2 (client credentials flow)
- **Key Endpoints**:
  - `POST /api/search/service_order_header` - Search invoices
  - `POST /api/search/service_order_operation` - Get operations
  - `POST /api/search/service_order_operation_item` - Get line items
  - `GET /api/customer/{customer_id}` - Get customer details

#### AutoIntegrate (Fleetio) API
- **Purpose**: Destination for repair order uploads
- **Base URL**: `https://api.autointegrate.com`
- **Authentication**: Basic auth (username/password)
- **Key Endpoints**:
  - `GET /RepairOrders?fleetId={id}&clientId={id}` - List repair orders
  - `POST /RepairOrders` - Create repair order
  - `DELETE /RepairOrders/{id}` - Cancel repair order
  - `GET /Vehicles?fleetId={id}&vin={vin}` - Look up vehicle

## Internal Dependencies

### 1. Excede SDK Integration

**Current SDK:** `excede_sdk/`

**Integration Point:** `infrastructure/excede_client.py` (`ExcedeGateway` class)

**Methods to Replace:**

#### a) `search_service_order_headers()` (Lines ~260-388)
```python
# Current:
result = self._client.dispatch(
    "excede_sdk.excede_api_client.api.service_order.post_api_search_service_order_header",
    body=criteria,
)

# Replace with your new SDK:
result = your_sdk.service_orders.search_headers(...)
```

**Critical Query:**
```python
# Get closed invoices for customer
where = f'CusId eq "{customer_id}" and Posted eq 1 and Estimate eq 0'
```

**Required Response Fields:**
- `Id` - Order ID
- `InvoiceSlsId` - Full invoice ID with sequence number
- `CusId` - Customer ID
- `UntId` - Vehicle unit ID
- `Vin` - Vehicle VIN
- `Posted` - 1 = closed/posted
- `Estimate` - 0 = real invoice
- `DateInvoice` - Invoice date
- `DteSlsOrder` - Order date
- `AmtInvoice` - Total invoice amount
- `AmtLabor` - Labor subtotal
- `AmtParts` - Parts subtotal
- `AmtTax` - Tax amount

#### b) `search_service_order_items()` (Lines ~447-496)
```python
# Current:
result = self._client.dispatch(
    "excede_sdk.excede_api_client.api.service_order_operation_item.post_api_search_service_order_operation_item",
    body=criteria,
)

# Replace with your new SDK:
result = your_sdk.service_orders.search_items(...)
```

**Critical Query:**
```python
# Get line items for specific invoice
where = f'SlsId eq "{invoice_id}"'
```

**Required Response Fields:**
- `SlsId` - Invoice ID
- `OpsId` - Operation ID
- `ItmId` - Item ID
- `ItmTyp` - Item type code (590=labor, 591=part, 594=fee, etc.)
- `Des` - Description
- `Qty` - Quantity
- `Price` - Unit price
- `PriceExt` - Extended price (qty * price)
- `ItmCost` - Item cost

#### c) `search_service_order_operations()` (Lines ~393-442)
```python
# Current:
result = self._client.dispatch(
    "excede_sdk.excede_api_client.api.service_order_operation.post_api_search_service_order_operation",
    body=criteria,
)

# Replace with your new SDK:
result = your_sdk.service_orders.search_operations(...)
```

**Critical Query:**
```python
# Get operations (complaints/cause/correction) for invoice
where = f'SlsId eq "{invoice_id}"'
```

**Required Response Fields:**
- `SlsId` - Invoice ID
- `OpsId` - Operation ID
- `Complaint` - Customer complaint
- `Cause` - Cause/diagnosis
- `Correction` - Correction performed

#### d) `get_customer_by_id()` (Lines ~902-939)
```python
# Current:
result = self._client.dispatch(
    "excede_sdk.excede_api_client.api.customer.get_api_customer_cus_id",
    cus_id=cus_id,
)

# Replace with your new SDK:
result = your_sdk.customers.get(customer_id)
```

**Required Response Fields:**
- `Id` - Customer ID
- `Name` - Customer name

### 2. Data Models

**Current Models:** From `excede_sdk.excede_api_client.models.*`

**Used Models:**
- `SVSLS` - Service order header
- `SVSLSITM` - Service order item
- `SVSLSOPS` - Service order operation
- `COCUS` - Customer
- `Unset` - Sentinel type for optional fields

**Files to Update:**
- `services/statement_service.py` - Import SVSLS model
- `services/batch_ro_orchestrator.py` - Import Unset type
- `infrastructure/excede_client.py` - All model imports

### 3. Configuration Dependencies

#### Environment Variables
```bash
# Excede Configuration
EXCEDE_BASE_URL=https://10335.procedesoftware.com/ExcedeAPI
EXCEDE_CLIENT_ID=...
EXCEDE_BRANCH_ID=101
EXCEDE_SUBJECT_TYPE=Employee
EXCEDE_SUBJECT=APIAPPS
EXCEDE_PASSWORD=...
EXCEDE_REQUEST_TIMEOUT=120  # Important!

# AutoIntegrate Configuration
AI_USERNAME=your.username
AI_PASSWORD=your_password
AI_FLEET_ID=12
AI_API_BASE=https://api.autointegrate.com
```

#### Configuration Files

**batch_ro_config.json:**
```json
{
  "fleet_id": 12,                         // AutoIntegrate fleet ID
  "contact_name": "Josh Vanderlaan",      // Contact for ROs
  "phone": "616-997-0022",
  "phone_ext": "1210",
  "submit_to_fleet": true,                // Submit ROs to fleet automatically
  "add_payment_fee": true,                // Add payment processing fee
  "payment_fee_rate": 0.0435,             // 4.35% fee rate
  "include_tax_in_fee": true,             // Include tax in fee calculation
  "ai_transaction_fee": 0.95,             // Flat transaction fee
  "itmtyp_labor": [590, 595],             // Excede item types = labor
  "itmtyp_part": [591, 597, 598],         // Excede item types = parts
  "itmtyp_fee": [594],                    // Excede item types = fees
  "default_service_code_id": 4837,        // AI service code for misc items
  "labor_rate": 140.0,                    // Default labor rate
  "cause_id": 6,                          // AI cause ID
  "correction_id": 19                     // AI correction ID
}
```

**customer_whitelist.json:**
```json
{
  "enabled_customers": [
    "C001",
    "C002",
    "C003"
  ],
  "customer_client_map": {
    "C001": "12345",  // Maps Excede customer ID to AI client ID
    "C002": "12346",
    "C003": "12347"
  }
}
```

## Data Flow Dependencies

```
┌─────────────────────────────────────────────────────────────────┐
│ API Request (batch_ro.py)                                      │
└───────────────┬─────────────────────────────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────────────────────────────┐
│ BatchROOrchestrator (batch_ro_orchestrator.py)                 │
│   - Coordinates overall workflow                               │
│   - Manages job tracking                                       │
└───────────────┬─────────────────────────────────────────────────┘
                │
                ├────────────────────────────────────────┐
                │                                        │
                ▼                                        ▼
┌──────────────────────────────────┐  ┌──────────────────────────────────┐
│ StatementService                 │  │ AutoIntegrateService             │
│ (statement_service.py)           │  │ (autointegrate_service.py)       │
│   - Get invoices owed            │  │   - List repair orders           │
│   - Get invoice details          │  │   - Create repair orders         │
│   - Uses ExcedeGateway          │  │   - Cancel repair orders         │
└──────────────┬───────────────────┘  └──────────────┬───────────────────┘
               │                                       │
               ▼                                       ▼
┌──────────────────────────────────┐  ┌──────────────────────────────────┐
│ ExcedeGateway                    │  │ AutoIntegrateClient              │
│ (infrastructure/excede_client.py)│  │ (infrastructure/                 │
│   - Wraps Excede SDK             │  │  autointegrate_client.py)        │
│   - Provides query methods       │  │   - HTTP client wrapper          │
│   ⚠️  SDK INTEGRATION POINT      │  │   - No Excede dependency         │
└──────────────┬───────────────────┘  └──────────────────────────────────┘
               │
               ▼
┌──────────────────────────────────┐
│ Excede SDK (excede_sdk/)         │
│   - Authentication               │
│   - HTTP client                  │
│   - Data models                  │
│   ⚠️  REPLACE WITH NEW SDK       │
└──────────────────────────────────┘
```

## Critical Business Logic

### 1. Item Type Categorization

Maps Excede `ItmTyp` codes to AutoIntegrate categories:

```python
def categorize_item(item_type: int, config: BatchROConfig) -> str:
    """
    Categorize item by type code.

    Args:
        item_type: Excede ItmTyp code
        config: Configuration with type mappings

    Returns:
        "labor", "part", "fee", or "misc"
    """
    if item_type in config.itmtyp_labor:
        return "labor"
    elif item_type in config.itmtyp_part:
        return "part"
    elif item_type in config.itmtyp_fee:
        return "fee"
    else:
        return "misc"
```

### 2. Fee Calculation

Adds payment processing fee to invoices:

```python
def calculate_fee(
    invoice_total: float,
    tax_amount: float,
    config: BatchROConfig
) -> float:
    """
    Calculate payment processing fee.

    Formula:
        base = invoice_total (+ tax if include_tax_in_fee)
        fee = (base * payment_fee_rate) + ai_transaction_fee

    Example:
        invoice_total = $575.50
        tax_amount = $45.00
        payment_fee_rate = 0.0435 (4.35%)
        ai_transaction_fee = $0.95
        include_tax_in_fee = True

        base = $575.50 + $45.00 = $620.50
        fee = ($620.50 * 0.0435) + $0.95
            = $26.99 + $0.95
            = $27.94
    """
    if not config.add_payment_fee:
        return 0.0

    base = invoice_total
    if config.include_tax_in_fee:
        base += tax_amount

    percentage_fee = base * config.payment_fee_rate
    total_fee = percentage_fee + config.ai_transaction_fee

    return round(total_fee, 2)
```

### 3. Quantity Normalization

AutoIntegrate requires integer quantities:

```python
def normalize_qty_price(qty: float, price: float) -> tuple[int, float]:
    """
    Convert fractional quantities to integer.

    AutoIntegrate API requires integer quantities.
    If qty has decimals, multiply price by qty and set qty to 1.

    Examples:
        qty=3.5, price=$140 → qty=1, price=$490
        qty=1.0, price=$15.50 → qty=1, price=$15.50
        qty=2.0, price=$25 → qty=2, price=$25
    """
    if qty % 1 == 0:  # Already integer
        return int(qty), round(price, 2)
    else:  # Has decimals
        adjusted_price = qty * price
        return 1, round(adjusted_price, 2)
```

### 4. Reconciliation Logic

Matches Excede invoices with AutoIntegrate repair orders:

```python
def reconcile(excede_invoices, ai_ros):
    """
    Match invoices to repair orders.

    Returns:
        - to_upload: Excede invoices not in AI
        - to_cancel: AI ROs not in Excede (orphans)
        - matched: Invoices already in AI
    """
    excede_ids = {inv["InvoiceSlsId"] for inv in excede_invoices}
    ai_ids = {ro["externalInvoiceNumber"] for ro in ai_ros}

    to_upload = excede_ids - ai_ids
    to_cancel = ai_ids - excede_ids
    matched = excede_ids & ai_ids

    return to_upload, to_cancel, matched
```

## Testing Dependencies

### Unit Tests
- Mock ExcedeGateway
- Mock AutoIntegrateClient
- Test fee calculation logic
- Test item categorization
- Test quantity normalization

### Integration Tests
- Test Excede queries (requires SDK)
- Test AutoIntegrate API (requires credentials)
- Test end-to-end sync (dry run)

### Environment Setup
```bash
# Create .env.test
cp .env .env.test

# Edit test values
EXCEDE_BASE_URL=https://test.procedesoftware.com/ExcedeAPI
AI_FLEET_ID=99  # Test fleet
```

## Migration Checklist

When replacing Excede SDK:

- [ ] Update `infrastructure/excede_client.py`
  - [ ] Replace `search_service_order_headers()`
  - [ ] Replace `search_service_order_items()`
  - [ ] Replace `search_service_order_operations()`
  - [ ] Replace `get_customer_by_id()`

- [ ] Update model imports in:
  - [ ] `services/statement_service.py`
  - [ ] `services/batch_ro_orchestrator.py`
  - [ ] `infrastructure/excede_client.py`

- [ ] Update `schemas/batch_ro.py` if models change

- [ ] Test critical queries:
  - [ ] Get closed invoices: `Posted eq 1 and Estimate eq 0`
  - [ ] Get line items: `SlsId eq "{invoice_id}"`
  - [ ] Get operations: `SlsId eq "{invoice_id}"`

- [ ] Test fee calculation logic

- [ ] Test end-to-end sync (dry run)

- [ ] Test actual sync with test customer

- [ ] Verify timeout setting: `EXCEDE_REQUEST_TIMEOUT=120`

## Common Issues

1. **Timeout on large customer invoice lists**
   - Increase `EXCEDE_REQUEST_TIMEOUT` to 180+
   - Consider pagination if customer has 500+ invoices

2. **Item type not categorized**
   - Add new `ItmTyp` codes to `batch_ro_config.json`
   - Check `itmtyp_labor`, `itmtyp_part`, `itmtyp_fee` arrays

3. **Fee calculation incorrect**
   - Verify `payment_fee_rate` (should be decimal, e.g., 0.0435 for 4.35%)
   - Check `include_tax_in_fee` setting
   - Verify `ai_transaction_fee` flat fee

4. **Customer not syncing**
   - Add to `customer_whitelist.json`
   - Reload whitelist: `POST /api/v1/batch-ro/whitelist/reload`
   - Verify customer_client_map has entry

5. **Vehicle not found in AutoIntegrate**
   - Vehicle must exist in AutoIntegrate first
   - VIN must match (last 8 digits used for lookup)
   - Add vehicle manually if needed
