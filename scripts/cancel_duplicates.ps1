# Cancel Duplicate Active ROs
# This script finds duplicate invoices and cancels the active ones (keeping paid versions)

$ErrorActionPreference = "Stop"

$apiBase = "http://localhost:8000/api/v1/batch-ro"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Cancel Duplicate ROs" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: Find duplicates
Write-Host "Step 1: Finding duplicate invoices..." -ForegroundColor Yellow
Write-Host ""

try {
    $duplicates = Invoke-RestMethod -Uri "$apiBase/duplicates/find" -Method Get
} catch {
    $errorMsg = $_.Exception.Message
    Write-Host "[ERROR] Failed to find duplicates: $errorMsg" -ForegroundColor Red
    exit 1
}

$totalDuplicates = $duplicates.total_duplicates

if ($totalDuplicates -eq 0) {
    Write-Host "No duplicates found! Nothing to cancel." -ForegroundColor Green
    exit 0
}

Write-Host "Found $totalDuplicates invoice(s) with duplicates:" -ForegroundColor Yellow
Write-Host ""

# Display the duplicates
foreach ($dup in $duplicates.duplicates) {
    $invoiceNum = $dup.invoice_number
    $totalRos = $dup.total_ros

    Write-Host "  Invoice: $invoiceNum ($totalRos RO(s))" -ForegroundColor White

    foreach ($ro in $dup.ros) {
        $roId = $ro.ro_id
        $status = $ro.status
        $statusName = $ro.status_name

        $color = "Gray"
        if ($status -eq 15) {
            $color = "Green"  # Paid - will keep
        } elseif ($status -eq 17) {
            $color = "DarkGray"  # Cancelled - already cancelled
        } else {
            $color = "Red"  # Active - will cancel
        }

        Write-Host "    - RO $roId : Status $status ($statusName)" -ForegroundColor $color
    }
    Write-Host ""
}

Write-Host "----------------------------------------" -ForegroundColor DarkGray
Write-Host ""
Write-Host "This will cancel the ACTIVE (red) ROs and keep the PAID (green) ones." -ForegroundColor Yellow
Write-Host ""
Write-Host "Do you want to proceed? (Y/N)" -ForegroundColor Cyan
$response = Read-Host

if ($response -ne "Y" -and $response -ne "y") {
    Write-Host ""
    Write-Host "Cancelled by user." -ForegroundColor Yellow
    exit 0
}

Write-Host ""
Write-Host "Step 2: Cancelling active duplicate ROs..." -ForegroundColor Yellow
Write-Host ""

# Extract invoice numbers
$invoiceNumbers = $duplicates.duplicates | ForEach-Object { $_.invoice_number }

# Build request body
$body = @{
    invoice_numbers = $invoiceNumbers
    reason = "Duplicate"
    reason_id = 3
} | ConvertTo-Json

# Cancel the duplicates
try {
    $result = Invoke-RestMethod -Uri "$apiBase/duplicates/cancel-active" `
        -Method Post `
        -Body $body `
        -ContentType "application/json"
} catch {
    $errorMsg = $_.Exception.Message
    Write-Host "[ERROR] Failed to cancel duplicates: $errorMsg" -ForegroundColor Red
    exit 1
}

Write-Host "Job ID: $($result.job_id)" -ForegroundColor Cyan
Write-Host "Status: $($result.status)" -ForegroundColor Cyan
Write-Host ""

# Display results
$totalCancelled = 0
$totalFailed = 0

$resultsCount = @($result.results).Count
Write-Host "Processing $resultsCount invoice(s)..." -ForegroundColor Yellow
Write-Host ""

foreach ($res in $result.results) {
    $invoiceNum = $res.invoice_number
    $cancelledCount = $res.cancelled_count

    if ($res.error) {
        Write-Host "  $invoiceNum : ERROR - $($res.error)" -ForegroundColor Red
        $totalFailed++
    } elseif ($res.message) {
        Write-Host "  $invoiceNum : $($res.message)" -ForegroundColor Gray
    } else {
        Write-Host "  $invoiceNum : Cancelled $cancelledCount RO(s)" -ForegroundColor Green
        $totalCancelled += $cancelledCount

        if ($res.cancelled_ros) {
            foreach ($cancelledRo in $res.cancelled_ros) {
                if ($cancelledRo.error) {
                    Write-Host "    - RO $($cancelledRo.ro_id) : FAILED - $($cancelledRo.error)" -ForegroundColor Red
                } else {
                    Write-Host "    - RO $($cancelledRo.ro_id) : Cancelled (was: $($cancelledRo.previous_status))" -ForegroundColor Green
                }
            }
        }
    }
}

Write-Host ""
Write-Host "Loop completed. Total cancelled in loop: $totalCancelled" -ForegroundColor Cyan

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Summary" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Total ROs Cancelled: $totalCancelled" -ForegroundColor $(if ($totalCancelled -gt 0) { "Green" } else { "Gray" })
if ($totalFailed -gt 0) {
    Write-Host "Total Failed: $totalFailed" -ForegroundColor Red
}
Write-Host ""
Write-Host "Done!" -ForegroundColor Green
Write-Host ""
