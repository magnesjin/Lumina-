# Usage:
#   powershell -ExecutionPolicy Bypass -File .\use-sqlserver.ps1
# Optionally override defaults:
#   DB_NAME=BlogSiteDB DB_HOST=localhost\SQLEXPRESS DB_USER="" DB_PASSWORD="" powershell -ExecutionPolicy Bypass -File .\use-sqlserver.ps1

# --- Load .env if present ---
$envFile = Join-Path (Get-Location) ".env"
if (Test-Path $envFile) {
    Write-Host "Loading .env from $envFile"
    Get-Content $envFile | ForEach-Object {
        $line = $_.Trim()
        if ($line -eq "" -or $line.StartsWith("#") -or -not ($line -like "*=*")) { return }
        $parts = $line -split "=", 2
        $name = $parts[0].Trim()
        $value = $parts[1]
        if (-not [string]::IsNullOrWhiteSpace($name)) {
            # Only set if not already set in the current process
            if ([string]::IsNullOrWhiteSpace([System.Environment]::GetEnvironmentVariable($name, "Process"))) {
                Set-Item -Path "Env:$name" -Value $value
            }
        }
    }
}

# --- Config defaults (can be overridden by .env or direct env) ---
$env:USE_SQL_SERVER = [string]::IsNullOrWhiteSpace($env:USE_SQL_SERVER) ? "1" : $env:USE_SQL_SERVER
$env:DB_NAME        = [string]::IsNullOrWhiteSpace($env:DB_NAME)        ? "BlogSiteDB" : $env:DB_NAME
$env:DB_HOST        = [string]::IsNullOrWhiteSpace($env:DB_HOST)        ? "localhost\SQLEXPRESS" : $env:DB_HOST
$env:DB_USER        = [string]::IsNullOrWhiteSpace($env:DB_USER)        ? "" : $env:DB_USER
$env:DB_PASSWORD    = [string]::IsNullOrWhiteSpace($env:DB_PASSWORD)    ? "" : $env:DB_PASSWORD
$env:DB_DRIVER      = [string]::IsNullOrWhiteSpace($env:DB_DRIVER)      ? "ODBC Driver 18 for SQL Server" : $env:DB_DRIVER
$env:DB_EXTRA_PARAMS= [string]::IsNullOrWhiteSpace($env:DB_EXTRA_PARAMS)? "Trusted_Connection=yes;TrustServerCertificate=yes;" : $env:DB_EXTRA_PARAMS

Write-Host "Using SQL Server connection:"
Write-Host "  USE_SQL_SERVER=$($env:USE_SQL_SERVER)"
Write-Host "  DB_NAME=$($env:DB_NAME)"
Write-Host "  DB_HOST=$($env:DB_HOST)"
Write-Host "  DB_USER=$($env:DB_USER)"
Write-Host "  DB_DRIVER=$($env:DB_DRIVER)"
Write-Host "  DB_EXTRA_PARAMS=$($env:DB_EXTRA_PARAMS)"

# Ensure deps
Write-Host "`nChecking dependencies (mssql-django, pyodbc)..."
pip show mssql-django | Out-Null
if ($LASTEXITCODE -ne 0) { pip install mssql-django }
pip show pyodbc | Out-Null
if ($LASTEXITCODE -ne 0) { pip install pyodbc }

# Apply migrations on SQL Server
Write-Host "`nApplying migrations to SQL Server..."
python manage.py migrate
if ($LASTEXITCODE -ne 0) { Write-Error "Migrations failed. Fix errors above." ; exit 1 }

# Show the active DB config for confirmation
Write-Host "`nActive DB configuration:"
python manage.py shell -c "from django.conf import settings; print(settings.DATABASES['default'])"

Write-Host "`nStarting Django dev server on SQL Server..."
python manage.py runserver

