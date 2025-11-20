# Excede Invoice Sync Script
# Automatically syncs invoices from Excede to AutoIntegrate
# Usage: powershell.exe -ExecutionPolicy Bypass -File "C:\NextGenProjects\ExcedeBackend\scripts\sync_invoices.ps1"

$ErrorActionPreference = "Stop"

# Configuration
$apiUrl = "http://localhost:8000/api/v1/batch-ro/sync"
$logFile = "C:\NextGenProjects\ExcedeBackend\logs\scheduler.log"

# Ensure log directory exists
$logDir = Split-Path $logFile -Parent
if (-not (Test-Path $logDir)) {
    New-Item -ItemType Directory -Path $logDir -Force | Out-Null
}

# Function to write log
function Write-Log {
    param($Message)
    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $logMessage = "[$timestamp] $Message"
    Write-Host $logMessage
    Add-Content -Path $logFile -Value $logMessage
}

Write-Log "=== Starting Excede Invoice Sync ==="

# Check if API is running
try {
    Write-Log "Checking if API is available..."
    $healthCheck = Invoke-RestMethod -Uri "http://localhost:8000/health" -Method Get -TimeoutSec 5 -ErrorAction Stop
    Write-Log "API is available"
} catch {
    Write-Log "ERROR: API is not available at http://localhost:8000. Make sure the FastAPI server is running."
    $errorMsg = $_.Exception.Message
    Write-Log "Error details: $errorMsg"
    exit 1
}

# Build request body
$body = @{
    customer_ids = @("100106", "10725")  # Add your customer IDs here
    config = @{
        fleet_id = 12
        default_service_code_id = 1  # Your default service code ID
        cause_id = 6  # Your cause ID
        add_payment_fee = $true
        payment_fee_rate = 0.0435  # Default rate (will be overridden by customer_fee_config.json)
        ai_transaction_fee = 0.95  # Default transaction fee
        include_tax_in_fee = $true
        submit_for_approval = $true
    }

    dry_run = $false  # Set to $true for testing without making changes
} | ConvertTo-Json -Depth 10

Write-Log "Sending sync request..."
Write-Log "Customers: 100106, 10725"

try {
    $response = Invoke-RestMethod -Uri $apiUrl -Method Post -Body $body -ContentType "application/json" -TimeoutSec 60

    Write-Log "SUCCESS: Job started"
    Write-Log "  Job ID: $($response.job_id)"
    Write-Log "  Status: $($response.status)"
    Write-Log "  Message: $($response.message)"

    # Wait a moment and check job status
    Start-Sleep -Seconds 2

    $jobStatusUrl = "http://localhost:8000/api/v1/batch-ro/jobs/$($response.job_id)"
    $jobStatus = Invoke-RestMethod -Uri $jobStatusUrl -Method Get -TimeoutSec 10

    Write-Log "  Progress: $($jobStatus.progress.processed)/$($jobStatus.progress.total) processed"
    Write-Log "  Succeeded: $($jobStatus.progress.succeeded)"
    Write-Log "  Failed: $($jobStatus.progress.failed)"

    Write-Log "=== Sync job started successfully ==="
    exit 0

} catch {
    Write-Log "ERROR: Failed to start sync"
    $errorMsg = $_.Exception.Message
    Write-Log "Error details: $errorMsg"

    if ($_.Exception.Response) {
        try {
            $reader = New-Object System.IO.StreamReader($_.Exception.Response.GetResponseStream())
            $reader.BaseStream.Position = 0
            $responseBody = $reader.ReadToEnd()
            Write-Log "Response body: $responseBody"
        } catch {
            Write-Log "Could not read response body"
        }
    }

    Write-Log "=== Sync job failed ==="
    exit 1
}
