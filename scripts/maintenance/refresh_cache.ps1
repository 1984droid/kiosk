# Refresh Cache Script
# Manually refresh all Redis cache entries for dashboards

param(
    [string[]]$Branches = @()
)

Write-Host "================================================================================" -ForegroundColor Cyan
Write-Host "                        CACHE REFRESH SCRIPT                                    " -ForegroundColor Cyan
Write-Host "================================================================================" -ForegroundColor Cyan
Write-Host ""

# Change to backend directory
$BackendDir = Split-Path -Parent $PSScriptRoot
Set-Location $BackendDir

Write-Host "Backend directory: $BackendDir" -ForegroundColor Gray
Write-Host ""

# Check if virtual environment exists
if (-not (Test-Path ".venv\Scripts\python.exe")) {
    Write-Host "ERROR: Virtual environment not found at .venv\" -ForegroundColor Red
    Write-Host "Please run setup first" -ForegroundColor Red
    exit 1
}

# Build command
$Command = ".venv\Scripts\python.exe"
$Args = @("scripts\refresh_cache.py")

if ($Branches.Count -gt 0) {
    $Args += "--branches"
    $Args += $Branches
    Write-Host "Refreshing specific branches: $($Branches -join ', ')" -ForegroundColor Yellow
} else {
    Write-Host "Refreshing all branches" -ForegroundColor Yellow
}

Write-Host ""

# Run the refresh script
& $Command @Args

# Check exit code
if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "Cache refresh completed successfully!" -ForegroundColor Green
} elseif ($LASTEXITCODE -eq 130) {
    Write-Host ""
    Write-Host "Cache refresh interrupted by user" -ForegroundColor Yellow
} else {
    Write-Host ""
    Write-Host "Cache refresh failed with errors" -ForegroundColor Red
    exit $LASTEXITCODE
}
