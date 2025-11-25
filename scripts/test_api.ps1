#Requires -Version 7.0
<#
.SYNOPSIS
    Test ExcedeBackend API endpoints

.DESCRIPTION
    Quick test script to verify ExcedeBackend API is working correctly.
    Tests health check, report generation, and file promotion.

.PARAMETER ApiBaseUrl
    Base URL of ExcedeBackend API (default: http://localhost:8000)

.EXAMPLE
    .\test_api.ps1

.EXAMPLE
    .\test_api.ps1 -ApiBaseUrl http://server:8000
#>

param(
    [Parameter(Mandatory=$false)]
    [string]$ApiBaseUrl = "http://localhost:8000"
)

$ErrorActionPreference = "Stop"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "ExcedeBackend API Test Suite" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Testing API at: $ApiBaseUrl" -ForegroundColor Yellow
Write-Host ""

$tests = 0
$passed = 0
$failed = 0

function Test-Endpoint {
    param(
        [string]$Name,
        [scriptblock]$Test
    )

    $script:tests++
    Write-Host "[$script:tests] Testing: $Name..." -ForegroundColor Cyan

    try {
        & $Test
        Write-Host "  ✓ PASSED" -ForegroundColor Green
        $script:passed++
    } catch {
        Write-Host "  ✗ FAILED: $($_.Exception.Message)" -ForegroundColor Red
        $script:failed++
    }

    Write-Host ""
}

# Test 1: Health Check
Test-Endpoint "Health Check" {
    $response = Invoke-RestMethod -Uri "$ApiBaseUrl/health" -Method GET -TimeoutSec 10
    if ($response.status -ne "healthy") {
        throw "Health check returned status: $($response.status)"
    }
    Write-Host "    Status: $($response.status)" -ForegroundColor Gray
}

# Test 2: Root Endpoint
Test-Endpoint "Root Endpoint" {
    $response = Invoke-RestMethod -Uri "$ApiBaseUrl/" -Method GET -TimeoutSec 10
    if (-not $response.service) {
        throw "Root endpoint did not return service info"
    }
    Write-Host "    Service: $($response.service)" -ForegroundColor Gray
    Write-Host "    Version: $($response.version)" -ForegroundColor Gray
}

# Test 3: API Docs Available
Test-Endpoint "API Documentation" {
    $response = Invoke-WebRequest -Uri "$ApiBaseUrl/docs" -Method GET -TimeoutSec 10
    if ($response.StatusCode -ne 200) {
        throw "API docs not accessible"
    }
    Write-Host "    Docs available at: $ApiBaseUrl/docs" -ForegroundColor Gray
}

# Test 4: List Pending Files
Test-Endpoint "List Pending Files" {
    $response = Invoke-RestMethod -Uri "$ApiBaseUrl/api/v1/reports/sales/pending?folder=reports" -Method GET -TimeoutSec 10
    Write-Host "    Pending files found: $($response.count)" -ForegroundColor Gray
}

# Test 5: Generate Small Test Report
Test-Endpoint "Generate Test Report (Small Date Range)" {
    $startDate = (Get-Date).AddDays(-7).ToString("yyyy-MM-ddT00:00:00")
    $endDate = (Get-Date).ToString("yyyy-MM-ddT23:59:59")

    $body = @{
        start_date = $startDate
        end_date = $endDate
        branch_201 = "201"
        roles = @(612, 620, 626, 631)
        posted_only = $true
        use_pending = $true
        auto_promote = $false
    } | ConvertTo-Json

    Write-Host "    Date range: $startDate to $endDate" -ForegroundColor Gray
    Write-Host "    Generating report (this may take 30-60 seconds)..." -ForegroundColor Gray

    $response = Invoke-RestMethod `
        -Uri "$ApiBaseUrl/api/v1/reports/sales/salesman" `
        -Method POST `
        -Body $body `
        -ContentType "application/json" `
        -TimeoutSec 120

    Write-Host "    Report type: $($response.report_type)" -ForegroundColor Gray
    Write-Host "    Employees: $($response.employee_count)" -ForegroundColor Gray
    Write-Host "    Rows: $($response.row_count)" -ForegroundColor Gray
    Write-Host "    Output: $($response.output_path)" -ForegroundColor Gray

    if ($response.row_count -eq 0) {
        Write-Host "    Warning: No data returned (may be expected if no sales in date range)" -ForegroundColor Yellow
    }
}

# Results Summary
Write-Host "========================================" -ForegroundColor $(if ($failed -eq 0) { "Green" } else { "Yellow" })
Write-Host "Test Results" -ForegroundColor $(if ($failed -eq 0) { "Green" } else { "Yellow" })
Write-Host "========================================" -ForegroundColor $(if ($failed -eq 0) { "Green" } else { "Yellow" })
Write-Host "  Total:  $tests"
Write-Host "  Passed: $passed" -ForegroundColor Green
Write-Host "  Failed: $failed" -ForegroundColor $(if ($failed -eq 0) { "Gray" } else { "Red" })
Write-Host ""

if ($failed -eq 0) {
    Write-Host "✓ All tests passed! ExcedeBackend API is working correctly." -ForegroundColor Green
    exit 0
} else {
    Write-Host "✗ Some tests failed. Check logs and configuration." -ForegroundColor Red
    exit 1
}
