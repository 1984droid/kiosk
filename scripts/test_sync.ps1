# Test Sync Script - Dry Run Mode
# This script tests the sync without making any actual changes
# Usage: powershell.exe -ExecutionPolicy Bypass -File "C:\NextGenProjects\ExcedeBackend\scripts\test_sync.ps1"

$ErrorActionPreference = "Stop"

Write-Host "=== Testing Excede Invoice Sync (DRY RUN) ===" -ForegroundColor Cyan
Write-Host ""

# Check if API is running
Write-Host "1. Checking if API is available..." -ForegroundColor Yellow
try {
    $health = Invoke-RestMethod -Uri "http://localhost:8000/health" -Method Get -TimeoutSec 5
    Write-Host "   [OK] API is running" -ForegroundColor Green
} catch {
    Write-Host "   [ERROR] API is NOT running!" -ForegroundColor Red
    Write-Host "   Please start the FastAPI server first:" -ForegroundColor Red
    Write-Host "   python -m uvicorn app.main:app --host 0.0.0.0 --port 8000" -ForegroundColor White
    exit 1
}

Write-Host ""

# Test sync with dry_run = true
Write-Host "2. Testing sync request (dry run mode)..." -ForegroundColor Yellow

$body = @{
    customer_ids = @("100106", "10725")
    config = @{
        fleet_id = 12345
        default_service_code_id = 1
        cause_id = 1
        add_payment_fee = $true
        payment_fee_rate = 0.0435
        ai_transaction_fee = 0.95
        include_tax_in_fee = $true
        submit_for_approval = $true
    }
    dry_run = $true
} | ConvertTo-Json -Depth 10

try {
    $response = Invoke-RestMethod -Uri "http://localhost:8000/api/v1/batch-ro/sync" -Method Post -Body $body -ContentType "application/json" -TimeoutSec 60

    Write-Host "   [OK] Sync request successful" -ForegroundColor Green
    Write-Host ""
    Write-Host "   Job ID: $($response.job_id)" -ForegroundColor White
    Write-Host "   Status: $($response.status)" -ForegroundColor White
    Write-Host "   Message: $($response.message)" -ForegroundColor White
    Write-Host ""

    # Wait for job to complete
    Write-Host "3. Monitoring job progress..." -ForegroundColor Yellow
    $jobId = $response.job_id
    $maxWait = 60
    $waited = 0

    do {
        Start-Sleep -Seconds 2
        $waited += 2

        $jobStatus = Invoke-RestMethod -Uri "http://localhost:8000/api/v1/batch-ro/jobs/$jobId" -Method Get -TimeoutSec 10

        Write-Host "   Status: $($jobStatus.status) | Processed: $($jobStatus.progress.processed)/$($jobStatus.progress.total) | Succeeded: $($jobStatus.progress.succeeded) | Failed: $($jobStatus.progress.failed)" -ForegroundColor Cyan

        if ($jobStatus.status -eq "completed" -or $jobStatus.status -eq "failed") {
            break
        }

    } while ($waited -lt $maxWait)

    Write-Host ""

    if ($jobStatus.status -eq "completed") {
        Write-Host "   [OK] Job completed successfully!" -ForegroundColor Green
        Write-Host ""
        Write-Host "   Final Stats:" -ForegroundColor White
        Write-Host "   - Total Processed: $($jobStatus.progress.processed)" -ForegroundColor White
        Write-Host "   - Succeeded: $($jobStatus.progress.succeeded)" -ForegroundColor White
        Write-Host "   - Failed: $($jobStatus.progress.failed)" -ForegroundColor White
        Write-Host ""
        Write-Host "   NOTE: This was a DRY RUN - no actual changes were made" -ForegroundColor Yellow
    } else {
        Write-Host "   [WARN] Job status: $($jobStatus.status)" -ForegroundColor Yellow
    }

    Write-Host ""
    Write-Host "=== Test Complete ===" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "To run the actual sync (making real changes), use:" -ForegroundColor White
    Write-Host "powershell.exe -ExecutionPolicy Bypass -File sync_invoices.ps1" -ForegroundColor Cyan
    Write-Host ""

} catch {
    Write-Host "   [ERROR] Request failed!" -ForegroundColor Red
    $errorMsg = $_.Exception.Message
    Write-Host "   Error Message: $errorMsg" -ForegroundColor Red
    exit 1
}
