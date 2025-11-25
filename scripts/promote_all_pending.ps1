#Requires -Version 7.0
<#
.SYNOPSIS
    Promote all .pending files via ExcedeBackend API

.DESCRIPTION
    Replacement for old promote_pending.ps1 script.
    Uses ExcedeBackend API to promote all pending report files.

.PARAMETER Folder
    Base folder to search for .pending files (default: reports)

.PARAMETER ApiBaseUrl
    Base URL of ExcedeBackend API (default: http://localhost:8000)

.PARAMETER TimeoutSec
    Timeout per file in seconds (default: 60)

.EXAMPLE
    .\promote_all_pending.ps1 -Folder reports

.EXAMPLE
    .\promote_all_pending.ps1 -Folder reports -ApiBaseUrl http://server:8000
#>

param(
    [Parameter(Mandatory=$false)]
    [string]$Folder = "reports",

    [Parameter(Mandatory=$false)]
    [string]$ApiBaseUrl = "http://localhost:8000",

    [Parameter(Mandatory=$false)]
    [int]$TimeoutSec = 60
)

$ErrorActionPreference = "Stop"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Promote Pending Files" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

try {
    # Get list of pending files from API
    Write-Host "[INFO] Fetching pending files from $Folder..." -ForegroundColor Cyan

    $response = Invoke-RestMethod `
        -Uri "$ApiBaseUrl/api/v1/reports/sales/pending?folder=$Folder" `
        -Method GET `
        -TimeoutSec 30 `
        -ErrorAction Stop

    $pendingFiles = $response.pending_files

    if ($pendingFiles.Count -eq 0) {
        Write-Host "[INFO] No pending files found" -ForegroundColor Yellow
        exit 0
    }

    Write-Host "[INFO] Found $($pendingFiles.Count) pending file(s)" -ForegroundColor Green
    Write-Host ""

    $promoted = 0
    $skipped = 0
    $cleaned = 0

    foreach ($file in $pendingFiles) {
        $filename = [System.IO.Path]::GetFileName($file.name)
        $baseFilename = $filename -replace '\.pending$', ''

        Write-Host "[PROMOTE] $filename..." -ForegroundColor Cyan

        try {
            $promoteResult = Invoke-RestMethod `
                -Uri "$ApiBaseUrl/api/v1/reports/sales/promote/$baseFilename" `
                -Method POST `
                -TimeoutSec $TimeoutSec `
                -ErrorAction Stop

            if ($promoteResult.success) {
                $promoted += $promoteResult.promoted_count
                Write-Host "  ✓ Promoted: $($promoteResult.promoted_count) file(s)" -ForegroundColor Green
            } else {
                Write-Host "  ✗ Failed to promote" -ForegroundColor Red
                $skipped++
            }
        } catch {
            Write-Host "  ✗ Error: $($_.Exception.Message)" -ForegroundColor Red
            $skipped++
        }
    }

    Write-Host ""
    Write-Host "========================================" -ForegroundColor Green
    Write-Host "Summary" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Green
    Write-Host "  Total Pending: $($pendingFiles.Count)"
    Write-Host "  Promoted:      $promoted" -ForegroundColor Green
    Write-Host "  Skipped:       $skipped" -ForegroundColor $(if ($skipped -gt 0) { "Yellow" } else { "Gray" })
    Write-Host ""

    exit 0

} catch {
    Write-Host ""
    Write-Host "[ERROR] Failed to promote files" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Red
    exit 1
}
