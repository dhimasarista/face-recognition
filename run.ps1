# Activate venv if exists
if (Test-Path ".venv\Scripts\Activate.ps1") {
    . .\.venv\Scripts\Activate.ps1
}

# Default port
param(
    [int]$port = 9000
)

uvicorn app.main:app --reload --host 127.0.0.1 --port $port
