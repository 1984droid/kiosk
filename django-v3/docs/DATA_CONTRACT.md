# API Data Contract

Complete schema definitions for all API endpoints and data models.

**Version:** 1.0
**Last Updated:** 2026-03-18

---

## Table of Contents

- [Authentication](#authentication)
- [Common Patterns](#common-patterns)
- [Data Models](#data-models)
- [Response Formats](#response-formats)
- [Error Responses](#error-responses)
- [Computed Fields](#computed-fields)

---

## Authentication

All API requests (except health checks) require API key authentication.

### Request Headers

```http
Authorization: ApiKey excede_xxxxxxxxxxxxxxxxxxxxx
Content-Type: application/json
Accept: application/json
```

### Response Headers

```http
Content-Type: application/json
X-Cache: HIT | MISS
X-Request-ID: uuid-v4
X-Response-Time: 45ms
API-Version: 1.0
```

---

## Common Patterns

### Pagination

All list endpoints return paginated results:

```json
{
  "count": 523,
  "next": "http://api.example.com/api/v1/branches/?page=2",
  "previous": null,
  "results": [...]
}
```

**Query Parameters:**
- `page` - Page number (default: 1)
- `page_size` - Items per page (default: 100, max: 1000)

### Filtering

```
GET /api/v1/service-orders/?brn_id=120&date_invoice_after=2026-01-01
```

### Ordering

```
GET /api/v1/employees/?ordering=-emp_lname,emp_fname
```

### Search

```
GET /api/v1/customers/?search=johnson
```

---

## Data Models

### Branch

**Endpoint:** `/api/v1/branches/`

**Model Fields:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `brn_id` | string(10) | ✅ | Primary key - Branch ID |
| `brn_name` | string(100) | ✅ | Branch name |
| `brn_desc` | string(200) | ❌ | Branch description |
| `active` | boolean | ✅ | Is branch active |
| `weekly_labor_goal` | decimal(10,2) | ❌ | Weekly labor revenue goal |
| `weekly_parts_goal` | decimal(10,2) | ❌ | Weekly parts revenue goal |
| `weekly_total_goal` | decimal(10,2) | ❌ | Weekly total revenue goal |
| `synced_at` | datetime | 🔒 | Last sync timestamp |
| `created_at` | datetime | 🔒 | Record creation timestamp |

🔒 = Read-only field

**Example:**

```json
{
  "brn_id": "120",
  "brn_name": "Main Service Center",
  "brn_desc": "Primary location - downtown",
  "active": true,
  "weekly_labor_goal": "25000.00",
  "weekly_parts_goal": "15000.00",
  "weekly_total_goal": "40000.00",
  "synced_at": "2026-03-18T15:30:00Z",
  "created_at": "2025-01-15T10:00:00Z"
}
```

**Custom Actions:**

```
GET /api/v1/branches/{brn_id}/stats/?days=30
```

Returns branch statistics for the specified period.

---

### Employee

**Endpoint:** `/api/v1/employees/`

**Model Fields:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `emp_id` | string(20) | ✅ | Primary key - Employee ID |
| `emp_fname` | string(50) | ✅ | First name |
| `emp_lname` | string(50) | ✅ | Last name |
| `emp_title` | string(50) | ❌ | Job title/position |
| `brn_id` | string(10) | ✅ | Foreign key to Branch |
| `active` | boolean | ✅ | Is employee active |
| `synced_at` | datetime | 🔒 | Last sync timestamp |
| `created_at` | datetime | 🔒 | Record creation timestamp |
| `full_name` | string | 🔒 | Computed: "fname lname" |

**Example:**

```json
{
  "emp_id": "T12345",
  "emp_fname": "John",
  "emp_lname": "Smith",
  "emp_title": "Service Technician",
  "brn_id": "120",
  "active": true,
  "full_name": "John Smith",
  "synced_at": "2026-03-18T15:30:00Z",
  "created_at": "2025-02-01T09:00:00Z"
}
```

**Custom Actions:**

```
GET /api/v1/employees/{emp_id}/punches/?days=7
GET /api/v1/employees/{emp_id}/stats/?days=30
```

---

### EmployeePunch

**Endpoint:** `/api/v1/employee-punches/`

**Model Fields:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | integer | 🔒 | Primary key |
| `emp_id` | string(20) | ✅ | Foreign key to Employee |
| `parent_punch_id` | integer | ❌ | Parent punch for splits |
| `punch_type` | string(20) | ✅ | Type of punch |
| `description` | text | ❌ | Punch description |
| `reason` | string(100) | ❌ | Reason for punch |
| `date_start` | datetime | ✅ | Clock-in time |
| `date_end` | datetime | ❌ | Clock-out time (null if clocked in) |
| `mins_elapsed` | integer | ❌ | Minutes elapsed |
| `hours_type` | string(20) | ❌ | Type of hours |
| `cost_per_hour` | decimal(10,2) | ❌ | Cost per hour |
| `updated_by_emp_id` | string(20) | ❌ | Employee who updated |
| `date_updated` | datetime | ❌ | Last update timestamp |
| `duration_hours` | decimal | 🔒 | Computed: mins_elapsed / 60 |
| `is_clocked_in` | boolean | 🔒 | Computed: date_end is null |

**Example:**

```json
{
  "id": 12345,
  "emp_id": "T12345",
  "punch_type": "Regular",
  "description": "Service work",
  "date_start": "2026-03-18T08:00:00Z",
  "date_end": "2026-03-18T17:00:00Z",
  "mins_elapsed": 540,
  "hours_type": "Regular",
  "cost_per_hour": "25.00",
  "duration_hours": 9.0,
  "is_clocked_in": false
}
```

**Custom Actions:**

```
GET /api/v1/employee-punches/clocked_in/
```

Returns all currently clocked-in employees.

---

### Customer

**Endpoint:** `/api/v1/customers/`

**Model Fields:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `cus_id` | string(50) | ✅ | Primary key - Customer ID |
| `cus_name` | string(100) | ✅ | Customer name |
| `cus_type` | string(20) | ❌ | Customer type (Fleet, Retail, etc.) |
| `cus_phone` | string(20) | ❌ | Phone number |
| `cus_email` | string(100) | ❌ | Email address |
| `active` | boolean | ✅ | Is customer active |
| `synced_at` | datetime | 🔒 | Last sync timestamp |
| `created_at` | datetime | 🔒 | Record creation timestamp |

**Example:**

```json
{
  "cus_id": "C12345",
  "cus_name": "ABC Fleet Services",
  "cus_type": "Fleet",
  "cus_phone": "(555) 123-4567",
  "cus_email": "billing@abcfleet.com",
  "active": true,
  "synced_at": "2026-03-18T15:30:00Z",
  "created_at": "2024-06-15T10:00:00Z"
}
```

---

### ServiceOrder

**Endpoint:** `/api/v1/service-orders/`

**List vs Detail:**
- **List** - Returns summary without nested operations/items
- **Detail** - Includes nested operations and items

**Model Fields:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | string(50) | ✅ | Primary key - Service Order # |
| `brn_id` | string(10) | ✅ | Foreign key to Branch |
| `cus_id` | string(50) | ❌ | Foreign key to Customer |
| `emp_id` | string(20) | ❌ | Foreign key to Employee (advisor) |
| `sls_typ_id` | string(20) | ❌ | Sales type ID |
| `unt_id` | string(50) | ❌ | Unit/vehicle ID |
| `status_code` | string(20) | ❌ | Order status |
| `estimate` | boolean | ❌ | Is this an estimate |
| `date_created` | datetime | ❌ | Created date |
| `date_promised` | datetime | ❌ | Promised completion date |
| `date_invoice` | datetime | ✅ | Invoice date |
| `date_closed` | datetime | ❌ | Closed date |
| `amt_labor` | decimal(10,2) | ❌ | Labor amount |
| `amt_parts` | decimal(10,2) | ❌ | Parts amount |
| `amt_sublet` | decimal(10,2) | ❌ | Sublet amount |
| `amt_misc` | decimal(10,2) | ❌ | Miscellaneous amount |
| `amt_supplies` | decimal(10,2) | ❌ | Supplies amount |
| `amt_diagnostic` | decimal(10,2) | ❌ | Diagnostic fees |
| `amt_subtotal` | decimal(10,2) | ❌ | Subtotal |
| `amt_tax` | decimal(10,2) | ❌ | Tax amount |
| `amt_total` | decimal(10,2) | ✅ | Total amount |
| `amt_cost_parts` | decimal(10,2) | ❌ | Parts cost |
| `amt_cost_sublet` | decimal(10,2) | ❌ | Sublet cost |
| `amt_cost_misc` | decimal(10,2) | ❌ | Misc cost |
| `amt_cost_total` | decimal(10,2) | ❌ | Total cost |
| `labor_profit` | decimal(10,2) | 🔒 | Computed: amt_labor (all profit) |
| `parts_profit` | decimal(10,2) | 🔒 | Computed: amt_parts - amt_cost_parts |
| `total_profit` | decimal(10,2) | 🔒 | Computed: amt_total - amt_cost_total |
| `operations` | array | 🔒 | Nested operations (detail only) |
| `items` | array | 🔒 | Nested items (detail only) |

**Example (List):**

```json
{
  "id": "SO123456",
  "brn_id": "120",
  "brn_name": "Main Service Center",
  "cus_id": "C12345",
  "date_invoice": "2026-03-18",
  "amt_labor": "450.00",
  "amt_parts": "275.50",
  "amt_total": "725.50",
  "labor_profit": "450.00",
  "parts_profit": "125.50",
  "total_profit": "575.50",
  "status_code": "Closed"
}
```

**Example (Detail):**

```json
{
  "id": "SO123456",
  "brn_id": "120",
  "cus_id": "C12345",
  "date_invoice": "2026-03-18",
  "amt_total": "725.50",
  "operations": [
    {
      "line_num": 1,
      "op_code": "OIL_CHANGE",
      "emp_id": "T12345",
      "hours_sold": 0.5,
      "hours_actual": 0.4,
      "labor_amount": "50.00"
    }
  ],
  "items": [
    {
      "line_num": 1,
      "part_number": "OIL-5W30-QT",
      "qty_shipped": 5,
      "unit_price": "8.99",
      "total_price": "44.95"
    }
  ]
}
```

**Custom Actions:**

```
GET /api/v1/service-orders/{id}/operations/
GET /api/v1/service-orders/{id}/items/
```

---

### PartsOrder

**Endpoint:** `/api/v1/parts-orders/`

Similar structure to ServiceOrder but for parts sales (Branch 180 only).

**Key Fields:**

| Field | Type | Description |
|-------|------|-------------|
| `id` | string(50) | Primary key |
| `brn_id` | string(10) | Branch (usually "180") |
| `cus_id` | string(50) | Customer |
| `date_invoice` | datetime | Invoice date |
| `amt_parts` | decimal(10,2) | Parts amount |
| `amt_cost_parts` | decimal(10,2) | Parts cost |
| `amt_total` | decimal(10,2) | Total amount |
| `items` | array | Nested items (detail only) |

---

### PartsTransfer

**Endpoint:** `/api/v1/parts-transfers/`

Inventory transfers between branches.

**Key Fields:**

| Field | Type | Description |
|-------|------|-------------|
| `id` | string(50) | Primary key |
| `from_brn_id` | string(10) | Source branch |
| `to_brn_id` | string(10) | Destination branch |
| `emp_id` | string(20) | Employee who created |
| `date_created` | datetime | Created date |
| `date_shipped` | datetime | Shipped date |
| `date_received` | datetime | Received date |
| `status` | string(20) | Transfer status |
| `items` | array | Nested items (detail only) |

---

## Response Formats

### Success Response (200 OK)

```json
{
  "count": 523,
  "next": "http://api.example.com/api/v1/branches/?page=2",
  "previous": null,
  "results": [
    {
      "brn_id": "120",
      "brn_name": "Main Service Center",
      ...
    }
  ]
}
```

### Created Response (201 Created)

```json
{
  "id": "WH123",
  "name": "Production Webhook",
  "url": "https://my-app.com/webhooks",
  "created_at": "2026-03-18T15:30:00Z"
}
```

### Accepted Response (202 Accepted)

For async tasks:

```json
{
  "task_id": "abc123-def456",
  "status": "PENDING",
  "message": "Task has been queued for execution"
}
```

---

## Error Responses

### 400 Bad Request

```json
{
  "error": "Invalid parameter",
  "detail": "days must be a positive integer"
}
```

### 401 Unauthorized

```json
{
  "detail": "Authentication credentials were not provided."
}
```

### 403 Forbidden

```json
{
  "detail": "You do not have permission to perform this action."
}
```

### 404 Not Found

```json
{
  "detail": "Not found."
}
```

### 429 Too Many Requests

```json
{
  "detail": "Request was throttled. Expected available in 3600 seconds."
}
```

### 500 Internal Server Error

```json
{
  "error": "Internal server error",
  "request_id": "5ba387af-d55a-479a-af74-37253e5bf0a2"
}
```

---

## Computed Fields

Several models include computed/derived fields:

### Employee

- `full_name` = `f"{emp_fname} {emp_lname}"`

### EmployeePunch

- `duration_hours` = `mins_elapsed / 60.0`
- `is_clocked_in` = `date_end is None`

### ServiceOrder

- `labor_profit` = `amt_labor` (all labor is profit)
- `parts_profit` = `amt_parts - amt_cost_parts`
- `total_profit` = `amt_total - amt_cost_total`

---

## Field Naming Conventions

The API uses the original Excede field naming conventions:

- `brn_` prefix for branch fields
- `emp_` prefix for employee fields
- `cus_` prefix for customer fields
- `amt_` prefix for monetary amounts
- `date_` prefix for datetime fields

---

## Data Types

| Type | Format | Example |
|------|--------|---------|
| `string` | UTF-8 text | `"Main Service"` |
| `integer` | Whole number | `12345` |
| `decimal` | Fixed precision | `"1250.50"` |
| `boolean` | true/false | `true` |
| `datetime` | ISO 8601 | `"2026-03-18T15:30:00Z"` |
| `array` | JSON array | `[1, 2, 3]` |
| `object` | JSON object | `{"key": "value"}` |

---

## Null Values

- Required fields: Never null
- Optional fields: May be `null`
- Computed fields: Never null (calculated)
- Read-only fields: System-managed

---

## Versioning

All endpoints are versioned in the URL:

```
/api/v1/branches/
/api/v2/branches/  (future)
```

Current version: **1.0**

For version information:
```
GET /api/versions/
GET /api/changelog/
```

---

**Last Updated:** 2026-03-18
**API Version:** 1.0
**Contact:** [Your support contact]
