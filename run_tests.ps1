# PowerShell script to ensure tests run in the virtual environment with the project's pinned dependencies
# Usage: .\run_tests.ps1

# Create venv and install dependencies if not present
if (-not (Test-Path -Path .venv\Scripts\Activate.ps1)) {
    python -m venv .venv
    . .\.venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip setuptools wheel
    pip install -r requirements.txt
} else {
    . .\.venv\Scripts\Activate.ps1
}

pytest -v

if ($LASTEXITCODE -ne 0) {
    Write-Error "Tests failed with exit code $LASTEXITCODE"
    exit $LASTEXITCODE
} else {
    Write-Host "All tests passed"
}
