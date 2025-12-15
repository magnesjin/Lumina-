# BlogSite

Simple Django blog page with authentication and SQL Server Express integration guidance.

## Requirements

- Python 3.12+
- pip
- Optional: SQL Server Express 2019+ with SQL Server Browser enabled
- Optional: `ODBC Driver 18 for SQL Server`

## Getting started

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install --upgrade pip
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe manage.py migrate
.\venv\Scripts\python.exe manage.py createsuperuser  # optional admin
.\venv\Scripts\python.exe manage.py runserver
```

Visit http://127.0.0.1:8000 to register, log in, and start posting.

## SQL Server Express setup

1. **Install SQL Express**
   - Download the SQL Server Express installer from Microsoft and choose the *Basic* setup.
   - Install *SQL Server Management Studio* (SSMS) for GUI management.
2. **Create the database**
   ```sql
   CREATE DATABASE BlogSiteDB;
   GO
   USE BlogSiteDB;
   GO
   CREATE LOGIN blog_user WITH PASSWORD = 'StrongPassword!';
   CREATE USER blog_user FOR LOGIN blog_user;
   ALTER ROLE db_owner ADD MEMBER blog_user;
   GO
   ```
3. **Enable TCP/IP**
   - Open *SQL Server Configuration Manager* → *SQL Server Network Configuration* → enable *TCP/IP*.
   - Restart the SQL Server service.
4. **Install ODBC driver**
   - Download and install `ODBC Driver 18 for SQL Server` from Microsoft.
5. **Trust certificates (dev only)**
   - If you use self-signed certificates locally, add `TrustServerCertificate=yes` to the connection options.

## Connecting Django to SQL Express

The project already includes `mssql-django` and `pyodbc`. To switch from SQLite to SQL Server:

1. Create a `.env` file (or set environment variables in PowerShell):

```powershell
$env:USE_SQL_SERVER = "1"
$env:DB_NAME = "BlogSiteDB"
$env:DB_USER = "blog_user"
$env:DB_PASSWORD = "StrongPassword!"
$env:DB_HOST = "localhost\\SQLEXPRESS"
$env:DB_DRIVER = "ODBC Driver 18 for SQL Server"
```

2. Run migrations with the same commands as above. Because `USE_SQL_SERVER=1`, Django will use the SQL Express database instead of SQLite and tables for users/blog posts will be created there.

3. Remove the variables (or set `USE_SQL_SERVER=0`) to continue using SQLite.

## Project layout

- `blogsite/settings.py` – configuration with optional SQL Server backend
- `posts/models.py` – `BlogPost` model
- `posts/forms.py` – post + registration forms
- `posts/views.py` – list/create posts plus login, logout, registration
- `templates/` – Bootstrap-based UI
- `static/` – placeholder for custom assets

## Copying to Another Device

### Files to Copy

Copy these files and folders to the new device:
- `blogsite/` (entire folder)
- `posts/` (entire folder)
- `templates/` (entire folder)
- `static/` (entire folder)
- `manage.py`
- `requirements.txt`
- `README.md`
- `.gitignore` (if using version control)

### Files NOT to Copy

Do NOT copy these (they will be recreated):
- `venv/` - Virtual environment (recreate on new device)
- `__pycache__/` - Python cache files
- `db.sqlite3` - Database file (recreate on new device)
- `*.pyc` - Compiled Python files

### Setup on New Device

1. **Copy the project files** (excluding files listed above)

2. **Create virtual environment:**
   ```powershell
   python -m venv venv
   ```

3. **Install dependencies:**
   ```powershell
   .\venv\Scripts\python.exe -m pip install --upgrade pip
   .\venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

4. **Run migrations** (creates fresh database):
   ```powershell
   .\venv\Scripts\python.exe manage.py migrate
   ```

5. **Create superuser** (optional):
   ```powershell
   .\venv\Scripts\python.exe manage.py createsuperuser
   ```

6. **Start the server:**
   ```powershell
   .\venv\Scripts\python.exe manage.py runserver
   ```

### Important Notes

- **Database**: The database (`db.sqlite3`) is not copied, so you'll start with a fresh database on the new device. If you need to migrate data, use Django's `dumpdata` and `loaddata` commands.
- **Settings**: The `SECRET_KEY` in `settings.py` should be changed for production. For development, the default is fine.
- **SQL Server**: If using SQL Server, update the connection settings in `blogsite/settings.py` or set environment variables to match the new device's SQL Server instance.

## Running tests

```powershell
.\venv\Scripts\python.exe manage.py test
```

