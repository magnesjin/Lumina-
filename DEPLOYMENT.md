# Django Blog - Production Deployment Guide

This guide covers deploying your Django blog to free hosting platforms with PostgreSQL database support.

## 📋 Prerequisites

- Git repository (push your code to GitHub/GitLab)
- Choose a hosting platform: **Railway**, **Render**, or **PythonAnywhere**

## 🚀 Deployment Options

### Option 1: Railway (Recommended ⭐)

**Why Railway?**
- Free tier: 500 hours/month + $5 credit
- Easy PostgreSQL integration
- Auto-deploys from GitHub
- Best for Django projects

**Steps:**

1. **Sign up** at [railway.app](https://railway.app) using your GitHub account

2. **Create new project**
   - Click "New Project" → "Deploy from GitHub repo"
   - Select your repository

3. **Add PostgreSQL database**
   - In your project → Click "New" → "Database" → "Add PostgreSQL"
   - Railway auto-generates `DATABASE_URL`

4. **Configure environment variables**
   - Go to your web service → "Variables" tab
   - Add these variables:
     ```
     SECRET_KEY=your-secret-key-here
     DEBUG=False
     ALLOWED_HOSTS=yourapp.railway.app
     CSRF_TRUSTED_ORIGINS=https://yourapp.railway.app
     ```
   - Generate SECRET_KEY:
     ```powershell
     python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
     ```

5. **Deploy**
   - Railway automatically deploys
   - Check logs for any errors
   - Visit your app at `https://yourapp.railway.app`

6. **Create superuser** (optional)
   - In Railway dashboard → Click your service
   - Go to "Settings" → scroll to "Deploy Logs"
   - You can run commands via their CLI:
     ```bash
     railway run python manage.py createsuperuser
     ```

---

### Option 2: Render

**Why Render?**
- Free tier with PostgreSQL
- Auto-deploys from GitHub
- 750 hours/month (spins down after 15 min inactivity)

**Steps:**

1. **Sign up** at [render.com](https://render.com)

2. **Create PostgreSQL database**
   - Dashboard → "New +" → "PostgreSQL"
   - Name: `blogsite-db`
   - Plan: Free
   - Copy the "Internal Database URL"

3. **Create web service**
   - Dashboard → "New +" → "Web Service"
   - Connect your GitHub repository
   - Configure:
     - **Name**: blogsite
     - **Runtime**: Python 3
     - **Build Command**: `./build.sh`
     - **Start Command**: `gunicorn blogsite.wsgi:application`

4. **Add environment variables**
   - In your web service → "Environment" tab:
     ```
     DATABASE_URL=<paste internal database URL>
     SECRET_KEY=<generate new key>
     DEBUG=False
     ALLOWED_HOSTS=yourapp.onrender.com
     CSRF_TRUSTED_ORIGINS=https://yourapp.onrender.com
     PYTHON_VERSION=3.12.0
     ```

5. **Deploy**
   - Render auto-deploys on git push
   - First deploy takes ~5-10 minutes
   - Visit `https://yourapp.onrender.com`

6. **Create superuser**
   - Go to "Shell" tab in web service
   - Run: `python manage.py createsuperuser`

---

### Option 3: PythonAnywhere

**Why PythonAnywhere?**
- Always free tier
- Easiest setup (web-based)
- Supports SQLite (but limited to 512MB)

**Steps:**

1. **Sign up** at [pythonanywhere.com](https://www.pythonanywhere.com)

2. **Upload your code**
   - Use "Bash console" → clone from Git:
     ```bash
     git clone https://github.com/yourusername/yourrepo.git
     cd yourrepo
     ```

3. **Set up virtual environment**
   ```bash
   mkvirtualenv --python=/usr/bin/python3.10 blogsite-env
   pip install -r requirements.txt
   ```

4. **Configure web app**
   - Go to "Web" tab → "Add a new web app"
   - Choose "Manual configuration" → Python 3.10
   - Set source code directory: `/home/yourusername/yourrepo`
   - Set working directory: `/home/yourusername/yourrepo`

5. **Edit WSGI file**
   - Click WSGI configuration file link
   - Replace content with:
     ```python
     import os
     import sys
     
     path = '/home/yourusername/yourrepo'
     if path not in sys.path:
         sys.path.append(path)
     
     os.environ['DJANGO_SETTINGS_MODULE'] = 'blogsite.settings'
     
     from django.core.wsgi import get_wsgi_application
     application = get_wsgi_application()
     ```

6. **Set environment variables**
   - In "Web" tab, scroll to "Environment variables"
   - Add:
     ```
     DEBUG=False
     SECRET_KEY=your-secret-key
     ALLOWED_HOSTS=yourusername.pythonanywhere.com
     ```

7. **Static files**
   - In "Web" tab → "Static files" section
   - Add: `/static/` → `/home/yourusername/yourrepo/staticfiles/`
   - Add: `/media/` → `/home/yourusername/yourrepo/media/`

8. **Run migrations**
   ```bash
   python manage.py migrate
   python manage.py collectstatic
   python manage.py createsuperuser
   ```

9. **Reload** your web app from the "Web" tab

---

## 🔐 Environment Variables Reference

Required variables for production:

| Variable | Description | Example |
|----------|-------------|---------|
| `SECRET_KEY` | Django secret key (generate new one!) | `django-insecure-xyz123...` |
| `DEBUG` | Debug mode (MUST be False in production) | `False` |
| `DATABASE_URL` | PostgreSQL connection string | `postgresql://user:pass@host:5432/db` |
| `ALLOWED_HOSTS` | Comma-separated allowed domains | `yourapp.railway.app` |
| `CSRF_TRUSTED_ORIGINS` | HTTPS origins for CSRF | `https://yourapp.railway.app` |

Optional variables:

| Variable | Description | Default |
|----------|-------------|---------|
| `SECURE_SSL_REDIRECT` | Force HTTPS redirect | `True` |

## 🎯 Post-Deployment Checklist

After deploying, verify:

- [ ] App loads at your deployment URL
- [ ] Static files (CSS) load correctly
- [ ] Can create an account
- [ ] Can login/logout
- [ ] Can create a blog post
- [ ] Can upload images (if using Railway/Render)
- [ ] Admin panel works at `/admin`

## 🐛 Troubleshooting

### Static files not loading
- Ensure `collectstatic` ran during build
- Check `STATIC_ROOT` and `STATIC_URL` in settings
- Verify WhiteNoise is in `MIDDLEWARE`

### Database errors
- Verify `DATABASE_URL` is set correctly
- Check migrations ran: `python manage.py showmigrations`
- Re-run migrations if needed

### 500 Internal Server Error
- Check deployment logs
- Ensure `DEBUG=False` is set
- Verify `ALLOWED_HOSTS` includes your domain
- Check `SECRET_KEY` is set

### App not accessible
- For Render: Free tier spins down after 15 min, first request will be slow
- Check if deployment succeeded in platform logs
- Verify domain in `ALLOWED_HOSTS`

## 📝 Local Development vs Production

Your project now supports multiple environments:

**Local Development (SQLite):**
```powershell
# No environment variables needed
python manage.py runserver
```

**Local Development with SQL Server:**
```powershell
$env:USE_SQL_SERVER = "True"
$env:DB_NAME = "BlogSiteDB"
$env:DB_USER = "blog_user"
$env:DB_PASSWORD = "YourPassword"
python manage.py runserver
```

**Production (PostgreSQL):**
- Uses `DATABASE_URL` environment variable
- DEBUG must be False
- HTTPS enforced
- Static files served by WhiteNoise

## 🔄 Continuous Deployment

All platforms support auto-deployment:

- **Push to GitHub** → Automatically deploys
- Check deployment logs for any errors
- No manual intervention needed

## 💡 Tips

1. **Use Railway or Render** for best experience with Django
2. **Monitor your free tier limits** to avoid unexpected charges
3. **Backup your database** periodically (use `dumpdata`)
4. **Use environment variables** for all secrets
5. **Test locally** before deploying:
   ```powershell
   python manage.py check --deploy
   ```

## 📚 Additional Resources

- [Django Deployment Checklist](https://docs.djangoproject.com/en/5.1/howto/deployment/checklist/)
- [Railway Documentation](https://docs.railway.app/)
- [Render Documentation](https://render.com/docs)
- [PythonAnywhere Django Tutorial](https://help.pythonanywhere.com/pages/DeployExistingDjangoProject/)

---

**Need help?** Check platform-specific documentation or open an issue in your repository.
