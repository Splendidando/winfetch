$ErrorActionPreference = "Stop"

$InstallDir = "$env:LOCALAPPDATA\winfetch"
$ExePath = "$InstallDir\winfetch.exe"
$DownloadUrl = "https://github.com/Splendidando/winfetch/releases/latest/download/winfetch.exe"

Write-Host "Installing winfetch..." -ForegroundColor Cyan

New-Item -ItemType Directory -Force -Path $InstallDir | Out-Null

Invoke-WebRequest -Uri $DownloadUrl -OutFile $ExePath

$UserPath = [Environment]::GetEnvironmentVariable("Path", "User")
if ($UserPath -notlike "*$InstallDir*") {
    [Environment]::SetEnvironmentVariable("Path", "$UserPath;$InstallDir", "User")
    $env:Path += ";$InstallDir"
}

Write-Host "Done! Restart your terminal and run 'winfetch'." -ForegroundColor Green