# ExcedeBackend Windows Service Setup Script
# This script automates the installation of ExcedeBackend as a Windows Service using NSSM

$ErrorActionPreference = "Stop"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  ExcedeBackend Service Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if running as Administrator
$isAdmin = ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)

if (-not $isAdmin) {
    Write-Host "[ERROR] This script must be run as Administrator!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Right-click PowerShell and select 'Run as Administrator'" -ForegroundColor Yellow
    exit 1
}

# Define paths
$projectPath = "C:\NextGenProjects\ExcedeBackend"
$pythonExe = "$projectPath\.venv\Scripts\python.exe"
$logsPath = "$projectPath\logs"
$serviceName = "ExcedeBackend"

Write-Host "Step 1: Checking prerequisites..." -ForegroundColor Yellow
Write-Host ""

# Check if project exists
if (-not (Test-Path $projectPath)) {
    Write-Host "[ERROR] Project not found at $projectPath" -ForegroundColor Red
    exit 1
}
Write-Host "  [OK] Project directory exists" -ForegroundColor Green

# Check if Python venv exists
if (-not (Test-Path $pythonExe)) {
    Write-Host "[ERROR] Python virtual environment not found" -ForegroundColor Red
    Write-Host "  Expected at: $pythonExe" -ForegroundColor Red
    exit 1
}
Write-Host "  [OK] Python virtual environment found" -ForegroundColor Green

# Check if NSSM is installed
$nssmPath = (Get-Command nssm -ErrorAction SilentlyContinue)

if (-not $nssmPath) {
    Write-Host ""
    Write-Host "[WARN] NSSM not found in PATH" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "NSSM (Non-Sucking Service Manager) is required to run the API as a Windows Service." -ForegroundColor White
    Write-Host ""
    Write-Host "Would you like to download and install NSSM now? (Y/N)" -ForegroundColor Cyan
    $response = Read-Host

    if ($response -eq "Y" -or $response -eq "y") {
        Write-Host ""
        Write-Host "Downloading NSSM..." -ForegroundColor Yellow

        $nssmUrl = "https://nssm.cc/release/nssm-2.24.zip"
        $nssmZip = "$env:TEMP\nssm.zip"
        $nssmExtract = "$env:TEMP\nssm"

        try {
            Invoke-WebRequest -Uri $nssmUrl -OutFile $nssmZip -UseBasicParsing
            Expand-Archive -Path $nssmZip -DestinationPath $nssmExtract -Force

            # Copy nssm.exe to System32
            $nssmExe = "$nssmExtract\nssm-2.24\win64\nssm.exe"
            if (Test-Path $nssmExe) {
                Copy-Item $nssmExe -Destination "C:\Windows\System32\nssm.exe" -Force
                Write-Host "  [OK] NSSM installed successfully" -ForegroundColor Green
            } else {
                Write-Host "  [ERROR] Could not find nssm.exe in downloaded archive" -ForegroundColor Red
                exit 1
            }

            # Clean up
            Remove-Item $nssmZip -Force
            Remove-Item $nssmExtract -Recurse -Force

        } catch {
            $errorMsg = $_.Exception.Message
            Write-Host "  [ERROR] Failed to download NSSM: $errorMsg" -ForegroundColor Red
            Write-Host ""
            Write-Host "Please download NSSM manually from https://nssm.cc/download" -ForegroundColor Yellow
            Write-Host "Extract and copy nssm.exe to C:\Windows\System32\" -ForegroundColor Yellow
            exit 1
        }
    } else {
        Write-Host ""
        Write-Host "Please install NSSM manually:" -ForegroundColor Yellow
        Write-Host "1. Download from: https://nssm.cc/download" -ForegroundColor White
        Write-Host "2. Extract the ZIP file" -ForegroundColor White
        Write-Host "3. Copy nssm.exe from win64 folder to C:\Windows\System32\" -ForegroundColor White
        Write-Host "4. Run this script again" -ForegroundColor White
        exit 0
    }
} else {
    Write-Host "  [OK] NSSM is installed" -ForegroundColor Green
}

Write-Host ""
Write-Host "Step 2: Creating logs directory..." -ForegroundColor Yellow

# Create logs directory if it doesn't exist
if (-not (Test-Path $logsPath)) {
    New-Item -ItemType Directory -Path $logsPath -Force | Out-Null
    Write-Host "  [OK] Logs directory created" -ForegroundColor Green
} else {
    Write-Host "  [OK] Logs directory exists" -ForegroundColor Green
}

Write-Host ""
Write-Host "Step 3: Checking if service already exists..." -ForegroundColor Yellow

# Check if service already exists
$existingService = Get-Service -Name $serviceName -ErrorAction SilentlyContinue

if ($existingService) {
    Write-Host "  [WARN] Service '$serviceName' already exists" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Would you like to remove and reinstall it? (Y/N)" -ForegroundColor Cyan
    $response = Read-Host

    if ($response -eq "Y" -or $response -eq "y") {
        Write-Host ""
        Write-Host "Stopping service..." -ForegroundColor Yellow
        nssm stop $serviceName

        Write-Host "Removing service..." -ForegroundColor Yellow
        nssm remove $serviceName confirm

        Write-Host "  [OK] Service removed" -ForegroundColor Green
    } else {
        Write-Host ""
        Write-Host "Exiting without changes." -ForegroundColor Yellow
        exit 0
    }
}

Write-Host ""
Write-Host "Step 4: Installing Windows Service..." -ForegroundColor Yellow

try {
    # Install the service
    nssm install $serviceName "$pythonExe" "-m uvicorn app.main:app --host 0.0.0.0 --port 8000"

    # Set working directory
    nssm set $serviceName AppDirectory "$projectPath"

    # Set service to start automatically
    nssm set $serviceName Start SERVICE_AUTO_START

    # Set description
    nssm set $serviceName Description "ExcedeBackend FastAPI Server - Invoice Sync Service"

    # Configure logging
    nssm set $serviceName AppStdout "$logsPath\service_stdout.log"
    nssm set $serviceName AppStderr "$logsPath\service_stderr.log"

    # Configure log rotation (10MB max, keep 3 rotations)
    nssm set $serviceName AppStdoutCreationDisposition 4
    nssm set $serviceName AppStderrCreationDisposition 4
    nssm set $serviceName AppRotateFiles 1
    nssm set $serviceName AppRotateOnline 1
    nssm set $serviceName AppRotateBytes 10485760

    # Configure restart behavior
    nssm set $serviceName AppThrottle 5000
    nssm set $serviceName AppExit Default Restart

    Write-Host "  [OK] Service installed successfully" -ForegroundColor Green

} catch {
    $errorMsg = $_.Exception.Message
    Write-Host "  [ERROR] Failed to install service: $errorMsg" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Step 5: Starting service..." -ForegroundColor Yellow

try {
    nssm start $serviceName
    Start-Sleep -Seconds 3

    $service = Get-Service -Name $serviceName
    if ($service.Status -eq "Running") {
        Write-Host "  [OK] Service started successfully" -ForegroundColor Green
    } else {
        Write-Host "  [WARN] Service status: $($service.Status)" -ForegroundColor Yellow
    }

} catch {
    $errorMsg = $_.Exception.Message
    Write-Host "  [ERROR] Failed to start service: $errorMsg" -ForegroundColor Red
    Write-Host ""
    Write-Host "Check the error log for details:" -ForegroundColor Yellow
    Write-Host "Get-Content $logsPath\service_stderr.log -Tail 50" -ForegroundColor White
    exit 1
}

Write-Host ""
Write-Host "Step 6: Verifying API is responding..." -ForegroundColor Yellow

Start-Sleep -Seconds 2

try {
    $health = Invoke-RestMethod -Uri "http://localhost:8000/health" -Method Get -TimeoutSec 10
    Write-Host "  [OK] API is responding" -ForegroundColor Green
} catch {
    Write-Host "  [WARN] API not responding yet (may still be starting up)" -ForegroundColor Yellow
    Write-Host "  Wait 10-20 seconds and check manually:" -ForegroundColor Yellow
    Write-Host "  Invoke-RestMethod http://localhost:8000/health" -ForegroundColor White
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Service Name: $serviceName" -ForegroundColor White
Write-Host "Status: " -NoNewline -ForegroundColor White
$service = Get-Service -Name $serviceName
Write-Host $service.Status -ForegroundColor $(if ($service.Status -eq "Running") { "Green" } else { "Yellow" })
Write-Host ""
Write-Host "Useful Commands:" -ForegroundColor Cyan
Write-Host "  nssm status $serviceName      - Check service status" -ForegroundColor White
Write-Host "  nssm stop $serviceName        - Stop service" -ForegroundColor White
Write-Host "  nssm start $serviceName       - Start service" -ForegroundColor White
Write-Host "  nssm restart $serviceName     - Restart service" -ForegroundColor White
Write-Host ""
Write-Host "Monitor Logs:" -ForegroundColor Cyan
Write-Host "  powershell -File scripts\monitor_logs.ps1" -ForegroundColor White
Write-Host ""
Write-Host "Check API Health:" -ForegroundColor Cyan
Write-Host "  Invoke-RestMethod http://localhost:8000/health" -ForegroundColor White
Write-Host ""
Write-Host "Would you like to open the log monitor now? (Y/N)" -ForegroundColor Cyan
$response = Read-Host

if ($response -eq "Y" -or $response -eq "y") {
    Write-Host ""
    Write-Host "Opening log monitor in new window..." -ForegroundColor Yellow
    Start-Process powershell -ArgumentList "-ExecutionPolicy Bypass -NoExit -File `"$projectPath\scripts\monitor_logs.ps1`""
}

Write-Host ""
Write-Host "Setup complete!" -ForegroundColor Green
Write-Host ""
