#Requires -Version 7.0
<#
.SYNOPSIS
    Monthly sales report workflow (Dec 2024 to Yesterday) with OneDrive Excel refresh

.DESCRIPTION
    Complete workflow for monthly sales reports:
    1. Generate CSV reports via ExcedeBackend API (Dec 1, 2024 through yesterday)
    2. Upload CSVs to OneDrive
    3. Download Excel file from OneDrive
    4. Refresh Excel data connections
    5. Upload refreshed Excel file back to OneDrive

.PARAMETER ConfigPath
    Path to configuration JSON file (default: config/daily_sales_report.json)

.PARAMETER StartDate
    Start date for report range (default: 2024-12-01)

.EXAMPLE
    .\sales_report_monthly_workflow.ps1

.EXAMPLE
    .\sales_report_monthly_workflow.ps1 -StartDate "2024-12-01"
#>

param(
    [Parameter(Mandatory=$false)]
    [string]$ConfigPath = "config/daily_sales_report.json",

    [Parameter(Mandatory=$false)]
    [string]$StartDate = "2024-12-01"
)

$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue" # Speed up Invoke-WebRequest

# Calculate end date (yesterday)
$EndDate = (Get-Date).AddDays(-1).ToString("yyyy-MM-dd")

# Resolve config path
if (-not [System.IO.Path]::IsPathRooted($ConfigPath)) {
    $ConfigPath = Join-Path $PSScriptRoot ".." $ConfigPath
}

# Load configuration
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Monthly Sales Report Workflow" -ForegroundColor Cyan
Write-Host "Date Range: $StartDate to $EndDate" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "[$(Get-Date -Format 'HH:mm:ss')] Loading configuration from: $ConfigPath" -ForegroundColor Cyan

if (-not (Test-Path $ConfigPath)) {
    Write-Host "[ERROR] Configuration file not found: $ConfigPath" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please create the configuration file. See config/daily_sales_report.example.json" -ForegroundColor Yellow
    exit 1
}

try {
    $config = Get-Content $ConfigPath -Raw | ConvertFrom-Json
} catch {
    Write-Host "[ERROR] Failed to parse configuration file: $_" -ForegroundColor Red
    exit 1
}

# Validate configuration
$requiredKeys = @("api_base_url", "onedrive_csv_folder", "onedrive_excel_file", "local_temp_folder")
foreach ($key in $requiredKeys) {
    if (-not $config.PSObject.Properties.Name.Contains($key)) {
        Write-Host "[ERROR] Missing required configuration key: $key" -ForegroundColor Red
        exit 1
    }
}

# Create temp folder if it doesn't exist
$tempFolder = $config.local_temp_folder
if (-not (Test-Path $tempFolder)) {
    New-Item -Path $tempFolder -ItemType Directory -Force | Out-Null
    Write-Host "[$(Get-Date -Format 'HH:mm:ss')] Created temp folder: $tempFolder" -ForegroundColor Green
}

# Log file
$logFile = Join-Path $tempFolder "monthly_workflow_$(Get-Date -Format 'yyyyMMdd_HHmmss').log"
function Write-Log {
    param([string]$Message, [string]$Level = "INFO")
    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $logMessage = "[$timestamp] [$Level] $Message"
    Add-Content -Path $logFile -Value $logMessage

    switch ($Level) {
        "ERROR" { Write-Host $Message -ForegroundColor Red }
        "WARN"  { Write-Host $Message -ForegroundColor Yellow }
        "SUCCESS" { Write-Host $Message -ForegroundColor Green }
        default { Write-Host $Message }
    }
}

Write-Log "Starting monthly sales report workflow"
Write-Log "Configuration loaded from: $ConfigPath"
Write-Log "Date range: $StartDate to $EndDate"

# ==================== STEP 1: Run Complete Workflow ====================
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Running Complete Workflow via API" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Log "Running complete workflow via API (synchronous mode)"

try {
    # Call the workflow endpoint with custom date range
    $workflowEndpoint = "$($config.api_base_url)/api/v1/reports/sales/workflow/daily?start_date=$StartDate&end_date=$EndDate&run_async=false"

    Write-Log "Calling workflow endpoint: $workflowEndpoint"

    $workflowResponse = Invoke-RestMethod `
        -Uri $workflowEndpoint `
        -Method POST `
        -ContentType "application/json" `
        -TimeoutSec 3600

    # Check if workflow succeeded
    if ($workflowResponse.status -ne "completed") {
        Write-Log "Workflow did not complete successfully: $($workflowResponse.status)" "ERROR"
        exit 1
    }

    $result = $workflowResponse.result

    Write-Log "Workflow completed successfully!" "SUCCESS"
    Write-Log "Duration: $([Math]::Round($result.duration_seconds, 1)) seconds"
    Write-Log "Date range: $StartDate to $EndDate"
    Write-Log ""
    Write-Log "Salesman report: $($result.csv_reports.salesman.rows) rows, $($result.csv_reports.salesman.employees) employees"
    Write-Log "Customer report: $($result.csv_reports.customer.rows) rows, $($result.csv_reports.customer.customers) customers"
    Write-Log ""
    Write-Log "CSV uploaded to OneDrive:"
    Write-Log "  - $($result.upload_results.salesman)"
    Write-Log "  - $($result.upload_results.customer)"
    Write-Log ""
    Write-Log "Excel refreshed and uploaded:"
    Write-Log "  - $($result.excel_upload.path)"
    Write-Log "  - Size: $($result.excel_upload.size) bytes"
    if ($result.excel_upload.attempts -gt 1) {
        Write-Log "  - Required $($result.excel_upload.attempts) attempts (file was locked)" "WARN"
    }

} catch {
    Write-Log "Failed to run workflow: $_" "ERROR"
    Write-Log $_.Exception.Message "ERROR"

    # Try to get more error details
    if ($_.ErrorDetails) {
        Write-Log "Error Details: $($_.ErrorDetails.Message)" "ERROR"
    }

    # Check if it's a web exception with response content
    $errorResponse = $_.Exception.Response
    if ($errorResponse) {
        try {
            $reader = [System.IO.StreamReader]::new($errorResponse.GetResponseStream())
            $responseBody = $reader.ReadToEnd()
            $reader.Close()
            Write-Log "API Response: $responseBody" "ERROR"
        } catch {
            Write-Log "Could not read error response" "WARN"
        }
    }

    exit 1
}

# ==================== Summary ====================
Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "Workflow Completed Successfully" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Summary:" -ForegroundColor Yellow
Write-Host "  Date Range:        $StartDate to $EndDate"
Write-Host "  Salesman CSV:      $($result.upload_results.salesman)"
Write-Host "  Customer CSV:      $($result.upload_results.customer)"
Write-Host "  Excel (refreshed): $($result.excel_upload.path)"
Write-Host "  Log File:          $logFile"
Write-Host ""
Write-Log "Workflow completed successfully" "SUCCESS"

exit 0
