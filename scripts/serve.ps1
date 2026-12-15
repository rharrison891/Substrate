param([string]$Python = "python", [int]$Port = 8000)
$ErrorActionPreference = "Stop"
& "$PSScriptRoot/build.ps1" -Python $Python
$site = Join-Path (Split-Path $PSScriptRoot -Parent) docs
Write-Host "Preview http://127.0.0.1:$Port/"
& $Python -m http.server $Port --bind 127.0.0.1 --directory $site
if ($LASTEXITCODE -ne 0) { throw "Preview server failed" }
