# Kiosk Dashboard System

## Overview

The kiosk dashboard system provides real-time, always-on displays for shop floor, service desk, and management areas. These dashboards are designed for large screens in kiosk mode, displaying motivational metrics without publicly shaming low performers.

## Architecture

The system follows clean layered architecture:

```
├── app/
│   ├── schemas/kiosk.py              # Pydantic models for all dashboard data
│   ├── services/
│   │   ├── kiosk_service.py          # Main service computing metrics from Excede data
│   │   └── kiosk_config_service.py   # Configuration and persistent storage (JSON files)
│   ├── api/v1/kiosk.py               # REST API endpoints
│   └── infrastructure/
│       └── excede_client.py          # Enhanced with company lookup caching
```

## Features

### 1. **Shop-Wide Performance (Scoreboard)**
- Vehicles completed today vs target
- Total billable hours today vs target
- On-time delivery rate
- Backlog (jobs in queue, hours in queue)
- Active technicians count

### 2. **Technician View (Grid of Tiles)**
For each technician:
- Today's billable hours vs daily target (progress bar)
- Jobs completed today
- Efficiency (billable hours / clocked hours)
- Current job & status (if punched in)
- Jobs queued with estimated hours
- Efficiency streak (days in a row at/above 100%)

### 3. **Service Writer Metrics**
- Quotes created/approved today
- Quote-to-approval conversion rate (30-day)
- Average time to get customer approval
- Jobs waiting for customer approval
- On-time promise rate

### 4. **Quality & Safety Metrics**
- Comeback rate (rolling 30 days)
- First-time-fix rate
- Days since last safety incident
- Comeback-free streak
- Milestone achievements (30/60/90 days)

### 5. **Blockers & Flow**
Jobs categorized by status:
- In progress (techs actively punched in)
- Ready to repair (assigned but not started)
- Waiting on parts (with backorder details)
- Waiting on customer
- Waiting for assignment (no tech assigned)
- Ready for pickup (all items complete)

### 6. **Motivational / Gamification**
- **Daily Mission**: Big progress bar showing team progress toward daily goals
- **Team Streaks**: Comeback-free days, safety incident-free days, techs at target
- **Most Improved**: Tracks improvement relative to personal averages (placeholder)

## API Endpoints

### Complete Dashboards (Single Endpoint)

#### `GET /api/v1/kiosk/shop-floor`
Complete shop floor dashboard for technician-focused displays.

**Query Parameters:**
- `branch_id` (optional): Filter by branch

**Recommended Refresh:** 1-2 minutes

**Response Example:**
```json
{
  "branch_id": "140",
  "as_of": "2025-11-21T15:30:00Z",
  "shop_performance": {
    "vehicles_completed_today": 12,
    "vehicles_target_today": 15,
    "vehicles_completion_pct": 80.0,
    "billable_hours_today": 72.5,
    "hours_target_today": 90.0,
    ...
  },
  "technician_grid": {
    "technicians": [
      {
        "emp_id": "TECH001",
        "emp_name": "John Smith",
        "hours_billable_today": 7.2,
        "hours_target_today": 8.0,
        "efficiency_pct": 105.2,
        "is_clocked_in": true,
        "current_job": {
          "sls_id": "RA140001234",
          "description": "Engine Repair",
          "customer_name": "ABC Company",
          "status_label": "Diagnosing",
          "hours_on_task": 1.5
        },
        "queued_jobs_count": 3,
        "efficiency_streak_days": 5
      },
      ...
    ]
  },
  "daily_mission": {
    "mission_title": "Today's Mission: Complete 15 Vehicles",
    "overall_progress_pct": 75.0,
    ...
  },
  "team_streaks": {
    "comeback_free_days": 45,
    "safety_incident_free_days": 120,
    ...
  }
}
```

#### `GET /api/v1/kiosk/service-desk`
Service desk dashboard for writer/advisor displays.

**Recommended Refresh:** 2-5 minutes

#### `GET /api/v1/kiosk/management`
Management dashboard for executive overview.

**Recommended Refresh:** 5 minutes

### Individual Metric Endpoints (For Custom Layouts)

#### `GET /api/v1/kiosk/metrics/shop-performance`
Shop scoreboard metrics only.

#### `GET /api/v1/kiosk/metrics/technicians`
Technician grid with all tech stats.

#### `GET /api/v1/kiosk/metrics/service-writers`
Summary of all service writers.

#### `GET /api/v1/kiosk/metrics/service-writers/{emp_id}`
Metrics for a specific service writer.

#### `GET /api/v1/kiosk/metrics/quality`
Quality and safety metrics.

#### `GET /api/v1/kiosk/metrics/flow`
Job flow and blocker metrics.

#### `GET /api/v1/kiosk/metrics/daily-mission`
Today's daily mission with progress.

#### `GET /api/v1/kiosk/metrics/team-streaks`
Team-wide streaks and achievements.

### Configuration Endpoints

#### `GET /api/v1/kiosk/config/targets`
Get shop-wide targets configuration (defaults + branch overrides).

#### `PUT /api/v1/kiosk/config/targets`
Update shop-wide targets.

**Example Request Body:**
```json
{
  "default_targets": {
    "branch_id": "DEFAULT",
    "daily_vehicles_target": 18,
    "daily_hours_target": 100.0,
    "on_time_delivery_target_pct": 92.0,
    "tech_daily_hours_target": 8.5,
    "tech_efficiency_target_pct": 105.0,
    "quote_conversion_target_pct": 75.0,
    "avg_approval_time_target_hours": 20.0
  },
  "branch_overrides": {
    "140": {
      "branch_id": "140",
      "daily_vehicles_target": 25,
      "daily_hours_target": 120.0,
      ...
    }
  }
}
```

#### `GET /api/v1/kiosk/config/targets/{branch_id}`
Get targets for a specific branch.

#### `PUT /api/v1/kiosk/config/targets/{branch_id}`
Update targets for a specific branch.

**Example:**
```bash
curl -X PUT "http://localhost:8000/api/v1/kiosk/config/targets/140" \
  -H "X-API-Key: your-api-key" \
  -H "Content-Type: application/json" \
  -d '{
    "branch_id": "140",
    "daily_vehicles_target": 20,
    "daily_hours_target": 90.0,
    "on_time_delivery_target_pct": 95.0,
    "tech_daily_hours_target": 9.0,
    "tech_efficiency_target_pct": 110.0,
    "quote_conversion_target_pct": 80.0,
    "avg_approval_time_target_hours": 18.0
  }'
```

#### `GET /api/v1/kiosk/config/safety`
Get safety metrics (automatically updates streaks).

**Query Parameters:**
- `branch_id` (optional): Filter by branch

#### `POST /api/v1/kiosk/config/safety/incident`
Record a safety incident and reset streak.

**Query Parameters:**
- `branch_id` (optional): Branch ID
- `incident_date` (optional): Date of incident (default: today)

**Example:**
```bash
curl -X POST "http://localhost:8000/api/v1/kiosk/config/safety/incident?branch_id=140" \
  -H "X-API-Key: your-api-key"
```

#### `POST /api/v1/kiosk/config/safety/comeback`
Record a comeback/rework and reset streak.

**Query Parameters:**
- `branch_id` (optional): Branch ID
- `comeback_date` (optional): Date of comeback (default: today)

#### `POST /api/v1/kiosk/config/tech-streak/{emp_id}`
Update a tech's efficiency streak.

**Query Parameters:**
- `met_target`: True if tech met/exceeded 100% efficiency today (required)
- `check_date` (optional): Date to update (default: today)

**Example:**
```bash
curl -X POST "http://localhost:8000/api/v1/kiosk/config/tech-streak/TECH001?met_target=true" \
  -H "X-API-Key: your-api-key"
```

## Configuration Storage

Configuration is stored in JSON files in `data/kiosk_config/`:

```
data/kiosk_config/
├── targets.json           # Shop and branch targets
├── safety_metrics.json    # Safety incidents and streaks
└── tech_streaks.json      # Technician efficiency streaks
```

These files are created automatically on first use with sensible defaults.

## How Data is Calculated

### Shop Performance
- **Vehicles Completed Today**: Count of service orders with `DateInvoice` = today and `Estimate` = 0
- **Billable Hours Today**: Sum of `HoursBill` from completed jobs today
- **On-Time Delivery**: Jobs where `DateInvoice` ≤ `DatePromise`
- **Backlog**: All open jobs (`Posted` = 0, `Estimate` = 0)

### Technician Metrics
- **Hours Billable**: Sum of `HoursActual` from all labor items assigned to tech today
- **Hours Clocked**: Sum of all punch durations (excluding lunch/break status codes 362, 381)
- **Efficiency**: `hours_billable / hours_clocked * 100`
- **Current Job**: Active punch (no end time, status not 362/381)
- **Queued Jobs**: Incomplete items where `EmpIdLbr` = tech and not currently being worked

### Service Writer Metrics
- **Quotes**: Service orders where `Estimate` = 1
- **Approved**: When estimate is converted, a new service order is created with `Estimate` = 0
- **Conversion Rate**: Approved / Created (rolling 30 days)
- **Waiting on Customer**: Open jobs with `Waiting` = 1

### Quality Metrics
- **Comeback Rate**: Jobs with `Comeback` = 1 / Total completed (rolling 30 days)
- **First-Time-Fix Rate**: 100% - Comeback Rate
- **Streaks**: Calculated from last incident/comeback dates stored in configuration

### Flow Categorization
- **In Progress**: Has active punch (item being worked on)
- **Ready to Repair**: Has tech assigned, no active punch
- **Waiting on Parts**: Any item has `QtyBackorder` > 0
- **Waiting on Customer**: Header has `Waiting` = 1
- **Waiting Assignment**: No tech assigned to any item
- **Ready for Pickup**: All items have `Complete` = 1

## Status Codes

The system uses Excede's company lookup table (`COLOOKUP`) for status labels:
- **Service Order Status**: `Name` = "SO_STATUS"
- **Operation Status**: `Name` = "SO_STATUS" (operations use same lookup)

Status codes are cached for performance. To look up a status code:

```python
status_label = gateway.get_status_label(100, "SO_STATUS")
# Returns human-readable label like "Open", "In Progress", etc.
```

## Usage Examples

### Setting Up Initial Targets

```bash
# 1. View current targets
curl "http://localhost:8000/api/v1/kiosk/config/targets" \
  -H "X-API-Key: your-api-key"

# 2. Update branch-specific targets
curl -X PUT "http://localhost:8000/api/v1/kiosk/config/targets/140" \
  -H "X-API-Key: your-api-key" \
  -H "Content-Type: application/json" \
  -d '{
    "branch_id": "140",
    "daily_vehicles_target": 20,
    "daily_hours_target": 95.0,
    "on_time_delivery_target_pct": 93.0,
    "tech_daily_hours_target": 8.5,
    "tech_efficiency_target_pct": 105.0,
    "quote_conversion_target_pct": 75.0,
    "avg_approval_time_target_hours": 22.0
  }'
```

### Daily End-of-Day Streak Updates

Create a scheduled job (cron/Task Scheduler) to update tech streaks:

```python
import requests
from datetime import date

API_KEY = "your-api-key"
BASE_URL = "http://localhost:8000/api/v1"

# Get all techs from technician grid
response = requests.get(
    f"{BASE_URL}/kiosk/metrics/technicians?branch_id=140",
    headers={"X-API-Key": API_KEY}
)
techs = response.json()["technicians"]

# Update streak for each tech
for tech in techs:
    met_target = tech["efficiency_pct"] >= 100.0

    requests.post(
        f"{BASE_URL}/kiosk/config/tech-streak/{tech['emp_id']}",
        params={"met_target": met_target},
        headers={"X-API-Key": API_KEY}
    )
```

### Recording Safety Incidents

```bash
# Record incident today
curl -X POST "http://localhost:8000/api/v1/kiosk/config/safety/incident?branch_id=140" \
  -H "X-API-Key: your-api-key"

# Record comeback today
curl -X POST "http://localhost:8000/api/v1/kiosk/config/safety/comeback?branch_id=140" \
  -H "X-API-Key: your-api-key"
```

## Frontend Integration

### HTML/JavaScript Example (Auto-Refresh)

```html
<!DOCTYPE html>
<html>
<head>
    <title>Shop Floor Dashboard</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #1a1a1a;
            color: #fff;
            margin: 0;
            padding: 20px;
        }
        .scoreboard {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 20px;
            margin-bottom: 30px;
        }
        .metric-card {
            background: #2a2a2a;
            padding: 20px;
            border-radius: 10px;
            text-align: center;
        }
        .metric-value {
            font-size: 3em;
            font-weight: bold;
            color: #4CAF50;
        }
        .metric-label {
            font-size: 1.2em;
            margin-top: 10px;
            color: #aaa;
        }
        .tech-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
            gap: 20px;
        }
        .tech-card {
            background: #2a2a2a;
            padding: 15px;
            border-radius: 10px;
        }
        .tech-name {
            font-size: 1.4em;
            font-weight: bold;
            margin-bottom: 10px;
        }
        .progress-bar {
            background: #444;
            height: 30px;
            border-radius: 15px;
            overflow: hidden;
            margin: 10px 0;
        }
        .progress-fill {
            background: linear-gradient(90deg, #4CAF50, #8BC34A);
            height: 100%;
            transition: width 0.3s;
        }
        .current-job {
            background: #3a3a3a;
            padding: 10px;
            border-radius: 5px;
            margin-top: 10px;
            font-size: 0.9em;
        }
    </style>
</head>
<body>
    <div id="dashboard"></div>

    <script>
        const API_KEY = 'your-api-key';
        const API_BASE = 'http://localhost:8000/api/v1';
        const BRANCH_ID = '140';
        const REFRESH_INTERVAL = 60000; // 1 minute

        async function fetchDashboard() {
            try {
                const response = await fetch(
                    `${API_BASE}/kiosk/shop-floor?branch_id=${BRANCH_ID}`,
                    { headers: { 'X-API-Key': API_KEY } }
                );
                const data = await response.json();
                renderDashboard(data);
            } catch (error) {
                console.error('Error fetching dashboard:', error);
            }
        }

        function renderDashboard(data) {
            const html = `
                <div class="scoreboard">
                    <div class="metric-card">
                        <div class="metric-value">${data.shop_performance.vehicles_completed_today}</div>
                        <div class="metric-label">Vehicles Completed</div>
                        <div style="font-size: 0.9em; color: #888;">
                            Target: ${data.shop_performance.vehicles_target_today}
                        </div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">${data.shop_performance.billable_hours_today.toFixed(1)}</div>
                        <div class="metric-label">Billable Hours</div>
                        <div style="font-size: 0.9em; color: #888;">
                            Target: ${data.shop_performance.hours_target_today}
                        </div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">${data.shop_performance.on_time_delivery_pct.toFixed(0)}%</div>
                        <div class="metric-label">On-Time Delivery</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">${data.team_streaks.comeback_free_days}</div>
                        <div class="metric-label">Comeback-Free Days</div>
                    </div>
                </div>

                <div class="tech-grid">
                    ${data.technician_grid.technicians.map(tech => `
                        <div class="tech-card">
                            <div class="tech-name">${tech.emp_name}</div>
                            <div>
                                Efficiency: <strong>${tech.efficiency_pct.toFixed(0)}%</strong>
                                ${tech.efficiency_streak_days > 0 ? `🔥 ${tech.efficiency_streak_days} days` : ''}
                            </div>
                            <div class="progress-bar">
                                <div class="progress-fill"
                                     style="width: ${tech.hours_completion_pct}%"></div>
                            </div>
                            <div>${tech.hours_billable_today.toFixed(1)}h / ${tech.hours_target_today}h</div>

                            ${tech.current_job ? `
                                <div class="current-job">
                                    <strong>Current Job:</strong> ${tech.current_job.sls_id}<br>
                                    ${tech.current_job.customer_name}<br>
                                    <em>${tech.current_job.status_label}</em>
                                </div>
                            ` : '<div style="color: #666; margin-top: 10px;">Not clocked in</div>'}

                            ${tech.queued_jobs_count > 0 ? `
                                <div style="margin-top: 10px; font-size: 0.9em; color: #aaa;">
                                    Queue: ${tech.queued_jobs_count} jobs (${tech.queued_hours_estimate}h)
                                </div>
                            ` : ''}
                        </div>
                    `).join('')}
                </div>
            `;

            document.getElementById('dashboard').innerHTML = html;
        }

        // Initial load
        fetchDashboard();

        // Auto-refresh
        setInterval(fetchDashboard, REFRESH_INTERVAL);
    </script>
</body>
</html>
```

## Troubleshooting

### Dashboard shows zero metrics
- Check that API key is correct
- Verify Excede SDK connection is working
- Check that service orders exist in Excede with expected fields populated

### Techs not showing current jobs
- Verify techs are punched in via `COEMPLBR` with no end time
- Check that punch status is not 362 (lunch) or 381 (break)
- Ensure `ParentItmId` on punch matches item ID

### Targets not saving
- Check that `data/kiosk_config/` directory exists and is writable
- Look for errors in logs related to JSON file writes

### Status labels showing as "Status 100" instead of names
- Verify company lookup table is accessible
- Check that `COLOOKUP` table has entries with `Name` = "SO_STATUS"
- Try clearing cache and restarting application

## Future Enhancements

Potential improvements (not yet implemented):
- Parts department metrics (requires purchase order data)
- Most improved tech calculation (requires historical data)
- Graphical charts/graphs for trends
- Shift-specific metrics (day shift vs night shift)
- Integration with time clock system for more accurate punch data
- Mobile-responsive views for tablets
- Alert notifications when metrics fall below thresholds

## Support

For questions or issues with the kiosk dashboard system, contact your development team or file an issue in the project repository.
