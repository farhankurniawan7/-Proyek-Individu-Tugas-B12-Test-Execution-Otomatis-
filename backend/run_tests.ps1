# Run pytest with coverage report
Write-Host "Running White Box Tests (WBT)..." -ForegroundColor Cyan
$env:PYTHONPATH = (Get-Location).Path
.\venv\Scripts\python -m pytest --cov=app tests/ --cov-report=term-missing
