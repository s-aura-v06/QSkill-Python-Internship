$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

Write-Host "Using Python 3.13..."

py -3.13 --version
if ($LASTEXITCODE -ne 0) { throw "Python 3.13 not found." }

if (-not (Test-Path ".venv\Scripts\python.exe")) {
    py -3.13 -m venv .venv
    if ($LASTEXITCODE -ne 0) { throw "VENV creation failed." }
}

$venvPython = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"

& $venvPython --version
& $venvPython -m pip install --upgrade pip
if ($LASTEXITCODE -ne 0) { throw "Pip upgrade failed." }

& $venvPython -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) { throw "Dependencies installation failed." }

if (-not (Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    $key = Read-Host "Enter Gemini API Key"
    if ([string]::IsNullOrWhiteSpace($key)) { throw "API key missing." }

    $bytes = New-Object byte[] 32
    $rng = [Security.Cryptography.RandomNumberGenerator]::Create()
    $rng.GetBytes($bytes)
    $rng.Dispose()
    $secret = -join ($bytes | ForEach-Object { $_.ToString("x2") })

    $envText = Get-Content ".env" -Raw
    $envText = $envText.Replace("replace-with-a-long-random-secret", $secret)
    $envText = $envText.Replace("your-gemini-api-key", $key.Trim())
    [System.IO.File]::WriteAllText(
        (Join-Path $PSScriptRoot ".env"),
        $envText,
        (New-Object System.Text.UTF8Encoding($false))
    )
}

& $venvPython -m unittest discover -s . -p "test_*.py" -v
if ($LASTEXITCODE -ne 0) { throw "Tests failed." }

Write-Host "SETUP COMPLETED" -ForegroundColor Green
