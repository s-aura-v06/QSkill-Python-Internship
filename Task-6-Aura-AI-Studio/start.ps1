$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
$venvPython = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $venvPython)) { throw "Virtual environment missing. Run .\setup.ps1 first." }
if (-not (Test-Path ".env")) { throw ".env missing. Run .\setup.ps1 first." }
& $venvPython run.py
