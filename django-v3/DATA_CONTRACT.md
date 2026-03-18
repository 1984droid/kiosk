# Excede Data Contract

**Version:** 1.0
**Last Updated:** March 18, 2026
**Purpose:** Define all data synced from Excede API to local database

---

## Table of Contents
1. [Master Data](#master-data) - Branches, Employees, Customers
2. [Service Operations](#service-operations) - Repair Orders
3. [Parts Sales](#parts-sales) - Counter Sales (Branch 180)
4. [Parts Transfers](#parts-transfers) - Inter-branch transfers

---

## Master Data

### COBRN - Branches
**Excede Table:** `COBRN`
**Purpose:** Branch/location information and goals
**Sync Frequency:** Daily (changes infrequently)

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `brn_id` | varchar(10) | Branch ID (PK) | "120", "180" |
| `brn_name` | varchar(100) | Branch name | "Main Shop" |
| `brn_desc` | varchar(200) | Description | "Primary service location" |
| `active` | boolean | Is branch active | true |

**Relationships:** Parent to ServiceOrders, Employees, etc.

---

### COEMP - Employees
**Excede Table:** `COEMP`
**Purpose:** Employee/technician/service writer information
**Sync Frequency:** Daily

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `emp_id` | varchar(20) | Employee ID (PK) | "EMP001" |
| `brn_id` | varchar(10) | Home branch (FK) | "120" |
| `emp_fname` | varchar(50) | First name | "John" |
| `emp_lname` | varchar(50) | Last name | "Smith" |
| `emp_title` | varchar(50) | Job title | "Technician" |
| `active` | boolean | Is employee active | true |

**Relationships:** Referenced by ServiceOrderOperations, ServiceOrders

---

### COCUS - Customers
**Excede Table:** `COCUS`
**Purpose:** Customer information for analytics
**Sync Frequency:** Daily

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `cus_id` | varchar(50) | Customer ID (PK) | "CUS12345" |
| `cus_name` | varchar(100) | Customer name | "ABC Company" |
| `cus_type` | varchar(20) | Customer type | "Commercial" |
| `cus_phone` | varchar(20) | Phone number | "555-1234" |
| `cus_email` | varchar(100) | Email | "contact@abc.com" |
| `active` | boolean | Is customer active | true |

**Relationships:** Referenced by ServiceOrders, PartsOrders

---

## Service Operations

### SVSLS - Service Order Headers
**Excede Table:** `SVSLS`
**Purpose:** Repair order summary with revenue and costs
**Sync Frequency:** Every 5 minutes
**Sync Strategy:** Incremental (DateInvoice >= last_sync)

| Field | Type | Description | Example | Required |
|-------|------|-------------|---------|----------|
| `id` | varchar(50) | RO Number (PK) | "RO-2024-001" | ✓ |
| `brn_id` | varchar(10) | Branch (FK) | "120" | ✓ |
| `cus_id` | varchar(50) | Customer (FK) | "CUS12345" | |
| `emp_id` | varchar(20) | Service Writer (FK) | "EMP001" | |
| `sls_typ_id` | varchar(20) | Order type | "SRGRAP" | |
| `date_created` | datetime | Date created | 2026-03-18 08:00 | |
| `date_promised` | datetime | Promise date | 2026-03-18 17:00 | |
| `date_invoice` | datetime | Invoice date | 2026-03-18 16:30 | ✓ |
| `date_closed` | datetime | Close date | 2026-03-18 16:45 | |
| `status_code` | varchar(20) | Status | "CLOSED" | |
| `estimate` | boolean | Is estimate | false | |
| `amt_labor` | decimal(10,2) | Labor revenue | 450.00 | ✓ |
| `amt_parts` | decimal(10,2) | Parts revenue | 280.50 | ✓ |
| `amt_sublet` | decimal(10,2) | Sublet revenue | 125.00 | ✓ |
| `amt_misc` | decimal(10,2) | Misc revenue | 45.00 | ✓ |
| `amt_supplies` | decimal(10,2) | Shop supplies | 22.50 | ✓ |
| `amt_diagnostic` | decimal(10,2) | Diagnostic fee | 95.00 | ✓ |
| `amt_subtotal` | decimal(10,2) | Subtotal | 1018.00 | ✓ |
| `amt_tax` | decimal(10,2) | Tax | 81.44 | |
| `amt_total` | decimal(10,2) | Total | 1099.44 | |
| `amt_cost_parts` | decimal(10,2) | Parts cost | 185.25 | ✓ |
| `amt_cost_sublet` | decimal(10,2) | Sublet cost | 110.00 | ✓ |
| `amt_cost_misc` | decimal(10,2) | Misc cost | 30.00 | ✓ |
| `amt_cost_total` | decimal(10,2) | Total cost | 325.25 | ✓ |

**Business Rules:**
- Labor profit = `amt_labor` (cost hidden intentionally)
- Parts profit = `amt_parts - amt_cost_parts`
- Total profit = `amt_subtotal - amt_cost_total`
- Only sync orders with `DateInvoice IS NOT NULL` and `Estimate = 0`

**Relationships:**
- Parent to ServiceOrderOperations (1:many)
- Parent to ServiceOrderItems (1:many)

---

### SVSLSOPS - Service Order Operations
**Excede Table:** `SVSLSOPS`
**Purpose:** Individual repair operations (labor detail)
**Sync Frequency:** Every 5 minutes
**Sync Strategy:** Fetch for all synced service orders

| Field | Type | Description | Example | Required |
|-------|------|-------------|---------|----------|
| `id` | bigint | Auto-increment (PK) | 12345 | ✓ |
| `service_order_id` | varchar(50) | RO Number (FK) | "RO-2024-001" | ✓ |
| `line_num` | int | Line number | 1 | |
| `op_code` | varchar(50) | Operation code | "OIL-CHANGE" | |
| `op_description` | text | Description | "Engine oil change" | |
| `emp_id` | varchar(20) | Technician (FK) | "EMP002" | |
| `hours_sold` | decimal(6,2) | Hours sold to customer | 1.5 | ✓ |
| `hours_actual` | decimal(6,2) | Actual hours worked | 1.2 | |
| `hours_flat_rate` | decimal(6,2) | Book time | 1.5 | |
| `labor_rate` | decimal(10,2) | Rate per hour | 125.00 | |
| `labor_amount` | decimal(10,2) | Labor amount | 187.50 | ✓ |
| `warranty` | boolean | Is warranty work | false | |
| `internal` | boolean | Is internal work | false | |

**Business Rules:**
- `labor_amount = hours_sold * labor_rate`
- Efficiency = `hours_flat_rate / hours_actual`
- Shop labor = NOT warranty AND NOT internal
- Warranty labor = warranty = true
- Internal labor = internal = true

**Relationships:** Child of ServiceOrder

---

### SVSLSITM - Service Order Items
**Excede Table:** `SVSLSITM`
**Purpose:** Parts used on repair orders
**Sync Frequency:** Every 5 minutes

| Field | Type | Description | Example | Required |
|-------|------|-------------|---------|----------|
| `id` | bigint | Auto-increment (PK) | 67890 | ✓ |
| `service_order_id` | varchar(50) | RO Number (FK) | "RO-2024-001" | ✓ |
| `line_num` | int | Line number | 1 | |
| `part_number` | varchar(100) | Part number | "OIL-FILTER-123" | ✓ |
| `description` | text | Part description | "Oil filter" | |
| `qty_ordered` | decimal(8,2) | Quantity ordered | 1.00 | |
| `qty_shipped` | decimal(8,2) | Quantity shipped | 1.00 | |
| `unit_price` | decimal(10,2) | Selling price per unit | 18.50 | ✓ |
| `unit_cost` | decimal(10,2) | Cost per unit | 12.25 | ✓ |
| `total_price` | decimal(10,2) | Total selling price | 18.50 | ✓ |
| `total_cost` | decimal(10,2) | Total cost | 12.25 | ✓ |

**Business Rules:**
- `total_price = qty_shipped * unit_price`
- `total_cost = qty_shipped * unit_cost`
- Parts profit = `total_price - total_cost`
- Parts margin % = `(profit / total_price) * 100`

**Relationships:** Child of ServiceOrder

---

## Parts Sales (Branch 180)

### PTSLS - Parts Orders (Counter Sales)
**Excede Table:** `PTSLS`
**Purpose:** Over-the-counter parts sales
**Sync Frequency:** Every 5 minutes
**Sync Strategy:** All branches, but primarily Branch 180

| Field | Type | Description | Example | Required |
|-------|------|-------------|---------|----------|
| `id` | varchar(50) | Parts order # (PK) | "PO-2024-001" | ✓ |
| `brn_id` | varchar(10) | Branch (FK) | "180" | ✓ |
| `cus_id` | varchar(50) | Customer (FK) | "CUS12345" | |
| `emp_id` | varchar(20) | Counter person (FK) | "EMP005" | |
| `date_created` | datetime | Date created | 2026-03-18 09:00 | |
| `date_invoice` | datetime | Invoice date | 2026-03-18 09:15 | ✓ |
| `amt_parts` | decimal(10,2) | Parts revenue | 125.00 | ✓ |
| `amt_cost_parts` | decimal(10,2) | Parts cost | 85.50 | ✓ |
| `amt_tax` | decimal(10,2) | Tax | 10.00 | |
| `amt_total` | decimal(10,2) | Total | 135.00 | |

**Business Rules:**
- Parts profit = `amt_parts - amt_cost_parts`
- Only sync invoiced orders (`date_invoice IS NOT NULL`)

**Relationships:** Parent to PartsOrderItems (1:many)

---

### PTSLSITM - Parts Order Items
**Excede Table:** `PTSLSITM`
**Purpose:** Individual parts on counter sales
**Sync Frequency:** Every 5 minutes

| Field | Type | Description | Example | Required |
|-------|------|-------------|---------|----------|
| `id` | bigint | Auto-increment (PK) | 11111 | ✓ |
| `parts_order_id` | varchar(50) | Parts order # (FK) | "PO-2024-001" | ✓ |
| `line_num` | int | Line number | 1 | |
| `part_number` | varchar(100) | Part number | "SPARK-PLUG-456" | ✓ |
| `description` | text | Description | "Spark plug" | |
| `qty_sold` | decimal(8,2) | Quantity sold | 4.00 | ✓ |
| `unit_price` | decimal(10,2) | Selling price | 8.50 | ✓ |
| `unit_cost` | decimal(10,2) | Cost | 5.75 | ✓ |
| `total_price` | decimal(10,2) | Total price | 34.00 | ✓ |
| `total_cost` | decimal(10,2) | Total cost | 23.00 | ✓ |

**Business Rules:**
- Same as service order items
- Track top-selling parts for inventory planning

**Relationships:** Child of PartsOrder

---

## Parts Transfers

### PTTRF - Parts Transfers
**Excede Table:** `PTTRF`
**Purpose:** Parts transferred between branches
**Sync Frequency:** Daily
**Use Case:** Track Branch 180 supporting other locations

| Field | Type | Description | Example | Required |
|-------|------|-------------|---------|----------|
| `id` | varchar(50) | Transfer # (PK) | "TRF-2024-001" | ✓ |
| `from_brn_id` | varchar(10) | Source branch (FK) | "180" | ✓ |
| `to_brn_id` | varchar(10) | Destination branch (FK) | "120" | ✓ |
| `emp_id` | varchar(20) | Employee (FK) | "EMP005" | |
| `date_created` | datetime | Created date | 2026-03-18 10:00 | |
| `date_shipped` | datetime | Ship date | 2026-03-18 11:00 | |
| `date_received` | datetime | Received date | 2026-03-18 14:00 | |
| `status` | varchar(20) | Status | "COMPLETED" | |
| `total_cost` | decimal(10,2) | Total cost | 245.50 | |

**Business Rules:**
- Track turnaround time: `date_received - date_created`
- Volume by destination branch
- Support metrics for Branch 180

**Relationships:** Parent to PartsTransferItems (1:many)

---

### PTTRFITM - Parts Transfer Items
**Excede Table:** `PTTRFITM`
**Purpose:** Individual parts transferred
**Sync Frequency:** Daily

| Field | Type | Description | Example | Required |
|-------|------|-------------|---------|----------|
| `id` | bigint | Auto-increment (PK) | 22222 | ✓ |
| `transfer_id` | varchar(50) | Transfer # (FK) | "TRF-2024-001" | ✓ |
| `line_num` | int | Line number | 1 | |
| `part_number` | varchar(100) | Part number | "BRAKE-PAD-789" | ✓ |
| `description` | text | Description | "Brake pads" | |
| `qty_transferred` | decimal(8,2) | Quantity | 2.00 | ✓ |
| `unit_cost` | decimal(10,2) | Cost per unit | 55.00 | ✓ |
| `total_cost` | decimal(10,2) | Total cost | 110.00 | ✓ |

**Relationships:** Child of PartsTransfer

---

## Sync Strategy

### Sync Order (Dependencies First)
1. **Master Data** (run first):
   - COBRN (Branches)
   - COEMP (Employees)
   - COCUS (Customers)

2. **Transactional Data** (run in parallel):
   - SVSLS → SVSLSOPS, SVSLSITM (service orders + children)
   - PTSLS → PTSLSITM (parts orders + children)
   - PTTRF → PTTRFITM (transfers + children)

### Incremental Sync Logic
```python
# For service orders (every 5 min)
WHERE DateInvoice >= last_sync_timestamp
  AND Estimate = 0
  AND BrnId IN (active_branches)

# For parts orders (every 5 min)
WHERE DateInvoice >= last_sync_timestamp
  AND BrnId IN (active_branches)

# For transfers (daily)
WHERE DateCreated >= DATE(NOW() - INTERVAL 7 DAYS)
```

### Error Handling
- **Foreign key violations:** Log and skip (orphan records)
- **Duplicate keys:** Upsert (update existing)
- **Missing data:** Use defaults (0 for amounts, NULL for optional)
- **API timeouts:** Retry 3 times with exponential backoff

---

## Data Retention

- **Service Orders:** Keep 2 years, archive older
- **Parts Orders:** Keep 2 years, archive older
- **Transfers:** Keep 1 year, archive older
- **Master Data:** Keep all (small tables)

---

## Analytics Queries (Examples)

### Labor Efficiency by Technician
```sql
SELECT
  emp_id,
  SUM(hours_flat_rate) / SUM(hours_actual) as efficiency,
  SUM(labor_amount) as total_revenue
FROM service_order_operations
WHERE date >= '2026-01-01'
GROUP BY emp_id;
```

### Parts Profit Margin
```sql
SELECT
  part_number,
  SUM(total_price - total_cost) as profit,
  SUM(total_price - total_cost) / SUM(total_price) * 100 as margin_pct
FROM service_order_items
GROUP BY part_number;
```

### Branch 180 Counter Sales
```sql
SELECT
  DATE(date_invoice) as date,
  SUM(amt_parts - amt_cost_parts) as daily_profit
FROM parts_orders
WHERE brn_id = '180'
GROUP BY DATE(date_invoice);
```

---

## Version History

- **1.0** (2026-03-18) - Initial data contract with all 10 tables
