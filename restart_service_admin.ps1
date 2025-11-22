# PowerShell script to restart ExcedeBackend service
# Run this as Administrator

Write-Host "Stopping ExcedeBackend service..." -ForegroundColor Yellow
Stop-Service -Name "ExcedeBackend" -Force

Write-Host "Waiting 3 seconds..." -ForegroundColor Yellow
Start-Sleep -Seconds 3

Write-Host "Starting ExcedeBackend service..." -ForegroundColor Green
Start-Service -Name "ExcedeBackend"

Write-Host "Service restarted successfully!" -ForegroundColor Green
Write-Host ""
Write-Host "Checking status..." -ForegroundColor Cyan
Get-Service -Name "ExcedeBackend" | Format-Table -AutoSize

Write-Host ""
Write-Host "Press any key to exit..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
