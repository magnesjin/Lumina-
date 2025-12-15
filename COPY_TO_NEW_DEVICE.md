# Copying Project to Another Device

## Quick Checklist

### ✅ Copy These Files/Folders:
```
blogsite/
posts/
templates/
static/
manage.py
requirements.txt
README.md
.gitignore
COPY_TO_NEW_DEVICE.md (this file)
```

### ❌ Do NOT Copy:
```
venv/              (Virtual environment - recreate on new device)
__pycache__/       (Python cache - auto-generated)
*.pyc              (Compiled Python files - auto-generated)
db.sqlite3         (Database - recreate on new device)
```

## Step-by-Step Setup on New Device

### 1. Copy Project Files
Copy only the files/folders listed above to the new device.

### 2. Open Terminal/PowerShell
Navigate to the project directory on the new device.

### 3. Create Virtual Environment
```powershell
python -m venv venv
```

### 4. Install Dependencies
```powershell
.\venv\Scripts\python.exe -m pip install --upgrade pip
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 5. Create Database
```powershell
.\venv\Scripts\python.exe manage.py migrate
```

### 6. (Optional) Create Admin User
```powershell
.\venv\Scripts\python.exe manage.py createsuperuser
```

### 7. Run Server
```powershell
.\venv\Scripts\python.exe manage.py runserver
```

Visit http://127.0.0.1:8000

## If Using SQL Server

If you want to use SQL Server on the new device, update the connection in `blogsite/settings.py` or set environment variables:

```powershell
$env:USE_SQL_SERVER = "1"
$env:DB_NAME = "master"
$env:DB_HOST = "localhost\SQLEXPRESS01"  # Update to match your server
$env:DB_EXTRA_PARAMS = "Trusted_Connection=yes;TrustServerCertificate=yes;"
```

Then run migrations again:
```powershell
.\venv\Scripts\python.exe manage.py migrate
```

## Migrating Data (Optional)

If you need to copy data from the old device:

**On old device:**
```powershell
.\venv\Scripts\python.exe manage.py dumpdata > data.json
```

**On new device (after setup):**
```powershell
.\venv\Scripts\python.exe manage.py loaddata data.json
```





