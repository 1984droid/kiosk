# WIP Report Usage Guide

This guide explains how to generate and access WIP (Work In Progress) reports in both **print** and **digital** formats.

## Overview

- **WIP (Print Version)**: PDF reports that can be downloaded or emailed to your team
- **DWIP (Digital Work In Progress)**: Real-time digital dashboard that auto-refreshes

## 1. Generating Print WIP Reports

### API Endpoints

#### Generate and Email WIP PDFs

**POST** `/api/v1/wip/generate`

Generate WIP PDFs for one or more branches and optionally email them.

**Query Parameters:**
- `branch_ids` (optional): List of branch IDs to generate. If not specified, generates for all branches.
- `email_to` (optional): Email address(es) to send reports to (comma or semicolon separated)
- `include_stats` (default: true): Include statistics in email body
- `consolidate` (default: true): Consolidate multiple PDFs into one email
- `dry_run` (default: false): Generate PDFs but don't send emails
- `limit` (default: 500): Maximum number of orders to include

**Example Usage:**

```bash
# 1. Generate PDFs for ALL branches and email them
curl -X POST "http://localhost:8000/api/v1/wip/generate?email_to=manager@company.com" \
  -H "x-api-key: your-api-key"

# 2. Generate PDFs for SPECIFIC branches only (140 and 170)
curl -X POST "http://localhost:8000/api/v1/wip/generate?branch_ids=140&branch_ids=170&email_to=team@company.com" \
  -H "x-api-key: your-api-key"

# 3. Generate PDFs for ONE branch only (140)
curl -X POST "http://localhost:8000/api/v1/wip/generate?branch_ids=140&email_to=team@company.com" \
  -H "x-api-key: your-api-key"

# 4. Generate for multiple recipients (semicolon or comma separated)
curl -X POST "http://localhost:8000/api/v1/wip/generate?email_to=manager@company.com;team@company.com;boss@company.com" \
  -H "x-api-key: your-api-key"

# 5. Test mode - Generate but DON'T send emails (to test first)
curl -X POST "http://localhost:8000/api/v1/wip/generate?branch_ids=140&email_to=test@company.com&dry_run=true" \
  -H "x-api-key: your-api-key"

# 6. Generate without emailing (just get file paths to PDFs)
curl -X POST "http://localhost:8000/api/v1/wip/generate" \
  -H "x-api-key: your-api-key"
```

**Using the Swagger UI (OpenAPI Docs):**

1. Go to `http://localhost:8000/docs`
2. Find the `/api/v1/wip/generate` endpoint under the "wip" section
3. Click "Try it out"
4. Fill in the parameters:
   - **branch_ids**: Leave empty for all branches, or add specific ones like `["140", "170"]`
   - **email_to**: Enter email addresses (e.g., `manager@company.com;team@company.com`)
   - **dry_run**: Set to `true` to test without sending emails
5. Click "Execute"

**Response:**
```json
{
  "generated_pdfs": {
    "140": "C:\\path\\to\\wip_reports\\20241121_143025\\Brn_140.pdf",
    "170": "C:\\path\\to\\wip_reports\\20241121_143025\\Brn_170.pdf"
  },
  "timestamp": "20241121_143025",
  "branch_count": 2,
  "email_status": [
    {
      "branches": [140, 170],
      "recipients": ["manager@company.com"],
      "attachments": ["Brn_140.pdf", "Brn_170.pdf"],
      "status": "sent"
    }
  ]
}
```

#### Download WIP PDF Directly

**GET** `/api/v1/wip/download/{branch_id}`

Generate and immediately download a WIP PDF for a specific branch.

**Example Usage:**

```bash
# Download PDF for branch 140
curl "http://localhost:8000/api/v1/wip/download/140" \
  -H "x-api-key: your-api-key" \
  --output WIP_Branch_140.pdf
```

Or simply visit the URL in your browser:
```
http://localhost:8000/api/v1/wip/download/140
```

## 2. Digital WIP Dashboard (DWIP)

### Accessing the DWIP Dashboard

**URL Pattern:** `/dashboard/department/{department_id}/dwip`

**Example:**
```
http://localhost:8000/dashboard/department/140/dwip
```

### Features:
- Real-time auto-refreshing dashboard (every hour by default)
- Shows all open work orders for the department
- Metrics displayed:
  - Total jobs
  - Flat hours
  - Actual hours
  - Live hours
  - Variance
  - Efficiency percentage
  - Active technicians
- Color-coded rows for stale jobs:
  - 10+ days: Light red
  - 20+ days: Medium red
  - 30+ days: Dark red
- Parts backorder indicators

## 3. Configuration

### Environment Variables

Add these to your `.env` file:

```bash
# SMTP Configuration (for emailing reports)
API_SMTP_HOST=smtp.office365.com
API_SMTP_PORT=587
API_SMTP_USER=your-email@company.com
API_SMTP_PASSWORD=your-password
API_SMTP_TLS=True

# WIP Report Settings
API_WIP_SENDER_NAME="WIP Reports"
API_WIP_SUBJECT_TEMPLATE="Branch {brn} Work-in-Progress"
API_WIP_BODY_TEMPLATE="Attached is the latest WIP PDF for branch {brn}."
API_WIP_PREPARED_BY="Josh Vanderlaan"
API_WIP_DEFAULT_RECIPIENTS="manager@company.com;team@company.com"
API_WIP_OUTPUT_DIRECTORY="./wip_reports"
```

## 4. Setting Up Scheduled Reports

### Option 1: Using Windows Task Scheduler

Create a PowerShell script to generate and email reports:

```powershell
# send_wip_reports.ps1
$apiKey = "your-api-key"
$apiUrl = "http://localhost:8000/api/v1/wip/generate"
$emailTo = "manager@company.com"

$response = Invoke-RestMethod -Uri "$apiUrl?email_to=$emailTo" `
    -Method POST `
    -Headers @{"x-api-key" = $apiKey}

Write-Output "WIP reports generated and sent: $($response.branch_count) branches"
```

Schedule this script to run daily/weekly using Task Scheduler.

### Option 2: Using cron (Linux/Mac)

```bash
# Add to crontab
# Run every Monday at 8 AM
0 8 * * 1 curl -X POST "http://localhost:8000/api/v1/wip/generate?email_to=manager@company.com" -H "x-api-key: your-api-key"
```

## 5. Team Access

### For Team Members Who Need Downloads:

1. Share the API endpoint: `http://your-server:8000/api/v1/wip/download/{branch_id}`
2. Team members can download PDFs directly by visiting the URL in their browser
3. No authentication needed if API key is configured in the application

### For Team Members Who Need Digital View:

1. Share the DWIP dashboard URL: `http://your-server:8000/dashboard/department/{department_id}/dwip`
2. Leave it open on a monitor for real-time updates
3. Auto-refreshes every hour

## 6. API Reference

### Get WIP Data (JSON)

**GET** `/api/v1/wip/data`

Returns raw WIP data in JSON format for custom integrations.

**Query Parameters:**
- `branch_id` (optional): Filter by branch ID
- `limit` (default: 500): Maximum number of orders
- `accurate_tech_counts` (default: false): Fetch items for accurate tech counts (slower)

### Get WIP Statistics

**GET** `/api/v1/wip/stats`

Returns formatted statistics for WIP reports by branch.

**Query Parameters:**
- `branch_id` (optional): Filter by branch ID
- `limit` (default: 500): Maximum number of orders

## Troubleshooting

### Emails Not Sending

1. Check SMTP configuration in `.env`
2. Verify SMTP credentials are correct
3. Check if firewall is blocking SMTP port (587)
4. Test with `dry_run=true` first to verify PDFs are generating

### PDFs Not Generating

1. Check if `reportlab` and `pandas` are installed
2. Verify write permissions on output directory
3. Check logs for font-related errors

### DWIP Dashboard Not Loading

1. Verify API key is correctly configured
2. Check if backend API is running
3. Open browser console for JavaScript errors
4. Verify department ID exists in the system

## Support

For issues or questions, contact your system administrator or check the project repository.
