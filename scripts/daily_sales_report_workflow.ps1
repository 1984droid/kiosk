#Requires -Version 7.0
<#
.SYNOPSIS
    Daily sales report workflow with OneDrive Excel refresh

.DESCRIPTION
    Complete workflow for daily sales reports:
    1. Generate CSV reports via ExcedeBackend API
    2. Upload CSVs to OneDrive
    3. Download Excel file from OneDrive
    4. Refresh Excel data connections
    5. Upload refreshed Excel file back to OneDrive

.PARAMETER ConfigPath
    Path to configuration JSON file (default: config/daily_sales_report.json)

.EXAMPLE
    .\daily_sales_report_workflow.ps1

.EXAMPLE
    .\daily_sales_report_workflow.ps1 -ConfigPath "C:\config\custom_config.json"
#>

param(
    [Parameter(Mandatory=$false)]
    [string]$ConfigPath = "config/daily_sales_report.json"
)

$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue" # Speed up Invoke-WebRequest

# Resolve config path
if (-not [System.IO.Path]::IsPathRooted($ConfigPath)) {
    $ConfigPath = Join-Path $PSScriptRoot ".." $ConfigPath
}

# Load configuration
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Daily Sales Report Workflow" -ForegroundColor Cyan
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
$logFile = Join-Path $tempFolder "workflow_$(Get-Date -Format 'yyyyMMdd_HHmmss').log"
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

Write-Log "Starting daily sales report workflow"
Write-Log "Configuration loaded from: $ConfigPath"

# ==================== STEP 1: Generate CSV Reports ====================
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Step 1: Generate CSV Reports" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Log "Step 1: Generating CSV reports via API"

try {
    # Build date range (yesterday's data)
    $yesterday = (Get-Date).AddDays(-1)
    $startDate = Get-Date $yesterday.Date -Format "yyyy-MM-ddT00:00:00"
    $endDate = Get-Date $yesterday.Date.AddDays(1).AddSeconds(-1) -Format "yyyy-MM-ddTHH:mm:ss"

    Write-Log "Date range: $startDate to $endDate"

    # Common request body
    $bodyTemplate = @{
        start_date = $startDate
        end_date = $endDate
        branch_201 = $config.branch_201 ?? "201"
        roles = $config.roles ?? @(612, 620, 626, 631)
        posted_only = $true
        use_pending = $true
        auto_promote = $true
    }

    # Generate salesman report
    Write-Log "Generating salesman report..."
    $salesmanEndpoint = "$($config.api_base_url)/api/v1/reports/sales/salesman"
    $salesmanBody = $bodyTemplate | ConvertTo-Json -Depth 10

    $salesmanResponse = Invoke-RestMethod `
        -Uri $salesmanEndpoint `
        -Method POST `
        -Body $salesmanBody `
        -ContentType "application/json" `
        -TimeoutSec 600

    $salesmanCsvPath = $salesmanResponse.output_path

    # Convert relative path to absolute
    if (-not [System.IO.Path]::IsPathRooted($salesmanCsvPath)) {
        $projectRoot = Split-Path $PSScriptRoot -Parent
        $salesmanCsvPath = Join-Path $projectRoot $salesmanCsvPath
        $salesmanCsvPath = [System.IO.Path]::GetFullPath($salesmanCsvPath)
    }

    Write-Log "Salesman report generated: $salesmanCsvPath" "SUCCESS"
    Write-Log "Salesman rows: $($salesmanResponse.row_count), Employees: $($salesmanResponse.employee_count)"

    # Generate customer report
    Write-Log "Generating customer report..."
    $customerEndpoint = "$($config.api_base_url)/api/v1/reports/sales/customer"
    $customerBody = $bodyTemplate | ConvertTo-Json -Depth 10

    $customerResponse = Invoke-RestMethod `
        -Uri $customerEndpoint `
        -Method POST `
        -Body $customerBody `
        -ContentType "application/json" `
        -TimeoutSec 600

    $customerCsvPath = $customerResponse.output_path

    # Handle empty response (no data)
    if ([string]::IsNullOrEmpty($customerCsvPath) -or $customerResponse.row_count -eq 0) {
        Write-Log "Customer report has no data, creating empty placeholder" "WARN"
        # Create empty CSV with headers
        $customerCsvPath = Join-Path (Split-Path $PSScriptRoot -Parent) "temp\sales_by_customer_empty.csv"
        "emp_id,name,cus_id,customer,period_start,period_end,role,parts_201,parts_other,labor_201,labor_other,cost_parts_201,cost_parts_other,commission" | Out-File -FilePath $customerCsvPath -Encoding UTF8
    } else {
        # Convert relative path to absolute
        if (-not [System.IO.Path]::IsPathRooted($customerCsvPath)) {
            $projectRoot = Split-Path $PSScriptRoot -Parent
            $customerCsvPath = Join-Path $projectRoot $customerCsvPath
            $customerCsvPath = [System.IO.Path]::GetFullPath($customerCsvPath)
        }
    }

    Write-Log "Customer report generated: $customerCsvPath" "SUCCESS"
    Write-Log "Customer rows: $($customerResponse.row_count), Customers: $($customerResponse.customer_count)"

} catch {
    Write-Log "Failed to generate report: $_" "ERROR"
    Write-Log $_.Exception.Message "ERROR"
    exit 1
}

# ==================== STEP 2: Upload CSV to OneDrive ====================
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Step 2: Upload CSVs to OneDrive" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Log "Step 2: Uploading CSV files to OneDrive"

try {
    if (-not (Test-Path $config.onedrive_csv_folder)) {
        Write-Log "Creating OneDrive CSV folder: $($config.onedrive_csv_folder)" "WARN"
        New-Item -Path $config.onedrive_csv_folder -ItemType Directory -Force | Out-Null
    }

    # Helper function to handle file promotion and upload
    function Upload-CsvToOneDrive {
        param(
            [string]$CsvPath,
            [string]$TargetFileName
        )

        # Check if file was auto-promoted (pending removed)
        if (-not (Test-Path $CsvPath) -and $CsvPath -like "*.pending") {
            $promotedPath = $CsvPath -replace '\.pending$', ''
            if (Test-Path $promotedPath) {
                Write-Log "File was auto-promoted to: $promotedPath" "SUCCESS"
                $CsvPath = $promotedPath
            }
        }

        if (-not (Test-Path $CsvPath)) {
            Write-Log "CSV file not found: $CsvPath" "ERROR"
            return $false
        }

        # Use fixed target name (e.g., sales_by_salesman_history_FACTS.csv)
        $oneDrivePath = Join-Path $config.onedrive_csv_folder $TargetFileName

        Write-Log "Copying: $CsvPath -> $oneDrivePath"
        Copy-Item -Path $CsvPath -Destination $oneDrivePath -Force

        # Wait for OneDrive sync
        $maxWait = 30
        $waited = 0
        $lastSize = -1
        while ($waited -lt $maxWait) {
            Start-Sleep -Seconds 2
            $waited += 2

            if (Test-Path $oneDrivePath) {
                $currentSize = (Get-Item $oneDrivePath).Length
                if ($currentSize -eq $lastSize -and $currentSize -gt 0) {
                    Write-Log "OneDrive sync confirmed: $TargetFileName ($currentSize bytes)" "SUCCESS"
                    return $true
                }
                $lastSize = $currentSize
            }
        }

        Write-Log "OneDrive sync timeout for $TargetFileName (waited $maxWait seconds)" "WARN"
        return $true
    }

    # Upload salesman report
    Upload-CsvToOneDrive -CsvPath $salesmanCsvPath -TargetFileName $config.salesman_csv_name

    # Upload customer report
    Upload-CsvToOneDrive -CsvPath $customerCsvPath -TargetFileName $config.customer_csv_name

} catch {
    Write-Log "Failed to upload CSVs to OneDrive: $_" "ERROR"
    exit 1
}

# ==================== STEP 3: Download Excel from OneDrive ====================
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Step 3: Download Excel from OneDrive" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Log "Step 3: Downloading Excel file from OneDrive"

try {
    $excelSourcePath = $config.onedrive_excel_file
    $excelTempPath = Join-Path $tempFolder (Split-Path $excelSourcePath -Leaf)

    if (-not (Test-Path $excelSourcePath)) {
        Write-Log "Excel file not found in OneDrive: $excelSourcePath" "ERROR"
        exit 1
    }

    Write-Log "Copying: $excelSourcePath -> $excelTempPath"
    Copy-Item -Path $excelSourcePath -Destination $excelTempPath -Force
    Write-Log "Excel file downloaded" "SUCCESS"

} catch {
    Write-Log "Failed to download Excel file: $_" "ERROR"
    exit 1
}

# ==================== STEP 4: Refresh Excel Data ====================
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Step 4: Refresh Excel Data Connections" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Log "Step 4: Refreshing Excel data connections"

try {
    Write-Log "Opening Excel application..."
    $excel = New-Object -ComObject Excel.Application
    $excel.Visible = $false
    $excel.DisplayAlerts = $false

    Write-Log "Opening workbook: $excelTempPath"
    $workbook = $excel.Workbooks.Open($excelTempPath)

    Write-Log "Refreshing all data connections..."
    $workbook.RefreshAll()

    # Wait for refresh to complete
    $excel.CalculateUntilAsyncQueriesDone()

    Write-Log "Saving workbook..."
    $workbook.Save()

    Write-Log "Closing workbook..."
    $workbook.Close($false)
    $excel.Quit()

    # Release COM objects
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($workbook) | Out-Null
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($excel) | Out-Null
    [System.GC]::Collect()
    [System.GC]::WaitForPendingFinalizers()

    Write-Log "Excel data refresh completed" "SUCCESS"

} catch {
    Write-Log "Failed to refresh Excel data: $_" "ERROR"

    # Try to cleanup Excel process
    try {
        if ($workbook) { $workbook.Close($false) }
        if ($excel) { $excel.Quit() }
        [System.Runtime.InteropServices.Marshal]::ReleaseComObject($workbook) | Out-Null
        [System.Runtime.InteropServices.Marshal]::ReleaseComObject($excel) | Out-Null
    } catch {}

    # Kill any stuck Excel processes
    Get-Process excel -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue

    exit 1
}

# ==================== STEP 5: Upload Refreshed Excel to OneDrive ====================
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Step 5: Upload Refreshed Excel to OneDrive" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Log "Step 5: Uploading refreshed Excel file to OneDrive"

try {
    Write-Log "Copying: $excelTempPath -> $excelSourcePath"
    Copy-Item -Path $excelTempPath -Destination $excelSourcePath -Force

    # Wait for OneDrive sync
    $maxWait = 60
    $waited = 0
    $lastSize = -1
    while ($waited -lt $maxWait) {
        Start-Sleep -Seconds 2
        $waited += 2

        if (Test-Path $excelSourcePath) {
            $currentSize = (Get-Item $excelSourcePath).Length
            if ($currentSize -eq $lastSize -and $currentSize -gt 0) {
                Write-Log "OneDrive sync confirmed (file size stable: $currentSize bytes)" "SUCCESS"
                break
            }
            $lastSize = $currentSize
        }
    }

    if ($waited -ge $maxWait) {
        Write-Log "OneDrive sync timeout (waited $maxWait seconds)" "WARN"
    }

} catch {
    Write-Log "Failed to upload Excel file to OneDrive: $_" "ERROR"
    exit 1
}

# ==================== Cleanup ====================
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Cleanup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Log "Cleaning up temporary files"

try {
    if ($config.cleanup_temp_files -eq $true) {
        Write-Log "Removing temp Excel file: $excelTempPath"
        Remove-Item $excelTempPath -Force -ErrorAction SilentlyContinue
    } else {
        Write-Log "Keeping temp files (cleanup_temp_files = false)"
    }
} catch {
    Write-Log "Cleanup warning: $_" "WARN"
}

# ==================== Summary ====================
Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "Workflow Completed Successfully" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Summary:" -ForegroundColor Yellow
Write-Host "  Salesman CSV:      $(Join-Path $config.onedrive_csv_folder $config.salesman_csv_name)"
Write-Host "  Customer CSV:      $(Join-Path $config.onedrive_csv_folder $config.customer_csv_name)"
Write-Host "  Excel (refreshed): $excelSourcePath"
Write-Host "  Log File:          $logFile"
Write-Host ""
Write-Log "Workflow completed successfully" "SUCCESS"

exit 0
