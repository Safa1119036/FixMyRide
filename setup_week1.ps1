$ErrorActionPreference = "Stop"

Write-Host "[1/5] Creating virtual environment..." -ForegroundColor Cyan
if (-not (Test-Path ".venv")) { py -m venv .venv }
$Python = ".\.venv\Scripts\python.exe"

Write-Host "[2/5] Installing dependencies..." -ForegroundColor Cyan
& $Python -m pip install --upgrade pip
& $Python -m pip install -r requirements.txt

Write-Host "[3/5] Preparing local environment..." -ForegroundColor Cyan
if (-not (Test-Path ".env")) { Copy-Item .env.example .env }

Write-Host "[4/5] Creating and applying database migrations..." -ForegroundColor Cyan
& $Python manage.py makemigrations accounts garage vehicles bookings
& $Python manage.py migrate
& $Python manage.py check

Write-Host "[5/5] Setup complete." -ForegroundColor Green
Write-Host "Create an admin user with: $Python manage.py createsuperuser"
Write-Host "Start the website with: $Python manage.py runserver"
