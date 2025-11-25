#Requires -Version 7.0
<#
.SYNOPSIS
    Generate sales reports via ExcedeBackend API

.DESCRIPTION
    Replacement for old Excede_Client export scripts.
    Calls ExcedeBackend API to generate sales by salesman or customer reports.
    Supports automatic file promotion.

.PARAMETER ApiBaseUrl
    Base URL of ExcedeBackend API (default: http://localhost:8000)

.PARAMETER ReportType
    Type of report: "salesman" or "customer" (default: salesman)

.PARAMETER StartDate
    Report start date (default: first day of last month)

.PARAMETER EndDate
    Report end date (default: last day of last month)

.PARAMETER MonthsBack
    Number of months to include (default: 1)

.PARAMETER AutoPromote
    Automatically promote .pending files to final (default: true)

.EXAMPLE
    .\scheduled_sales_report.ps1 -ReportType salesman

.EXAMPLE
    .\scheduled_sales_report.ps1 -ReportType customer -MonthsBack 3 -AutoPromote $false
#>

param(
    [Parameter(Mandatory=$false)]
    [string]$ApiBaseUrl = "http://localhost:8000",

    [Parameter(Mandatory=$false)]
    [ValidateSet("salesman", "customer")]
    [string]$ReportType = "salesman",

    [Parameter(Mandatory=$false)]
    [datetime]$StartDate,

    [Parameter(Mandatory=$false)]
    [datetime]$EndDate,

    [Parameter(Mandatory=$false)]
    [int]$MonthsBack = 1,

    [Parameter(Mandatory=$false)]
    [bool]$AutoPromote = $true,

    [Parameter(Mandatory=$false)]
    [string]$Branch201 = "201",

    [Parameter(Mandatory=$false)]
    [int[]]$Roles = @(612, 620, 626, 631),

    [Parameter(Mandatory=$false)]
    [int]$TimeoutSec = 600
)

$ErrorActionPreference = "Stop"

# Calculate date range if not provided
if (-not $StartDate -or -not $EndDate) {
    $today = Get-Date
    $firstDayLastMonth = $today.AddMonths(-1).ToString("yyyy-MM-01")
    $lastDayLastMonth = (Get-Date $firstDayLastMonth).AddMonths(1).AddDays(-1)

    $StartDate = Get-Date $firstDayLastMonth
    $EndDate = $lastDayLastMonth

    if ($MonthsBack -gt 1) {
        $StartDate = $StartDate.AddMonths(-($MonthsBack - 1))
    }
}

# Build request body
$body = @{
    start_date = $StartDate.ToString("yyyy-MM-ddTHH:mm:ss")
    end_date = $EndDate.ToString("yyyy-MM-ddTHH:mm:ss")
    branch_201 = $Branch201
    roles = $Roles
    posted_only = $true
    use_pending = $true
    auto_promote = $AutoPromote
} | ConvertTo-Json -Depth 10

$endpoint = "$ApiBaseUrl/api/v1/reports/sales/$ReportType"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Excede Sales Report Generator" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Configuration:" -ForegroundColor Yellow
Write-Host "  Report Type: $ReportType"
Write-Host "  Date Range:  $($StartDate.ToString('yyyy-MM-dd')) to $($EndDate.ToString('yyyy-MM-dd'))"
Write-Host "  Branch 201:  $Branch201"
Write-Host "  Roles:       $($Roles -join ', ')"
Write-Host "  Auto Promote: $AutoPromote"
Write-Host "  Endpoint:    $endpoint"
Write-Host ""

try {
    Write-Host "[$(Get-Date -Format 'HH:mm:ss')] Starting report generation..." -ForegroundColor Cyan

    $response = Invoke-RestMethod `
        -Uri $endpoint `
        -Method POST `
        -Body $body `
        -ContentType "application/json" `
        -TimeoutSec $TimeoutSec `
        -ErrorAction Stop

    Write-Host ""
    Write-Host "========================================" -ForegroundColor Green
    Write-Host "✓ Report Generation Successful" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Results:" -ForegroundColor Yellow
    Write-Host "  Output Path:    $($response.output_path)"
    Write-Host "  Period:         $($response.period_start) to $($response.period_end)"
    Write-Host "  Employees:      $($response.employee_count)"
    Write-Host "  Total Rows:     $($response.row_count)"
    Write-Host "  File Promoted:  $($response.promoted)"

    if ($response.errors -and $response.errors.Count -gt 0) {
        Write-Host ""
        Write-Host "Warnings:" -ForegroundColor Yellow
        foreach ($error in $response.errors) {
            Write-Host "  - $error" -ForegroundColor Yellow
        }
    }

    Write-Host ""
    Write-Host "[$(Get-Date -Format 'HH:mm:ss')] Report completed successfully" -ForegroundColor Green

    exit 0

} catch {
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Red
    Write-Host "✗ Report Generation Failed" -ForegroundColor Red
    Write-Host "========================================" -ForegroundColor Red
    Write-Host ""
    Write-Host "Error Details:" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Red

    if ($_.Exception.Response) {
        $reader = New-Object System.IO.StreamReader($_.Exception.Response.GetResponseStream())
        $responseBody = $reader.ReadToEnd()
        Write-Host ""
        Write-Host "API Response:" -ForegroundColor Red
        Write-Host $responseBody -ForegroundColor Red
    }

    Write-Host ""
    Write-Host "[$(Get-Date -Format 'HH:mm:ss')] Report failed" -ForegroundColor Red

    exit 1
}
