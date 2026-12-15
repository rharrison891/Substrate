param([string]$Python = "python")
$ErrorActionPreference = "Stop"
Push-Location (Split-Path $PSScriptRoot -Parent)
try {
    & $Python scripts/build.py
    if ($LASTEXITCODE -ne 0) { throw "Site build failed ($LASTEXITCODE)" }
} finally {
    Pop-Location
}
