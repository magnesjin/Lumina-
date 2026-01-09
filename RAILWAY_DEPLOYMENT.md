# Railway Deployment - Step-by-Step Guide

## Prerequisites
- [ ] GitHub account
- [ ] Code pushed to GitHub repository
- [ ] Railway account (free - sign up with GitHub)

---

## Step 1: Push Your Code to GitHub

If you haven't already:

```powershell
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Prepare project for Railway deployment"

# Create a new repository on GitHub, then:
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git branch -M main
git push -u origin main
```

---

## Step 2: Sign Up for Railway

1. Go to **https://railway.app**
2. Click **"Login"** or **"Start a New Project"**
3. Choose **"Login with GitHub"**
4. Authorize Railway to access your GitHub account

---

## Step 3: Create a New Project

1. Click **"New Project"** button
2. Select **"Deploy from GitHub repo"**
3. Grant Railway access to your repositories (if prompted)
4. Select your blog repository from the list
5. Railway will automatically detect it's a Python project

---

## Step 4: Add PostgreSQL Database

1. In your project dashboard, click **"+ New"** button
2. Select **"Database"**
3. Choose **"Add PostgreSQL"**
4. Railway automatically:
   - Creates the database
   - Generates a `DATABASE_URL` variable
   - Links it to your web service

---

## Step 5: Configure Environment Variables

1. Click on your **web service** (not the database)
2. Go to the **"Variables"** tab
3. Click **"+ New Variable"** and add these:

### Required Variables:

**SECRET_KEY**
```
Generate a new key by running locally:
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

Copy the output and paste it here
```

**DEBUG**
```
False
```

**ALLOWED_HOSTS**
```
YOUR_APP_NAME.railway.app
```
(Replace YOUR_APP_NAME with your actual Railway domain - you'll see it in the deployment logs)

**CSRF_TRUSTED_ORIGINS**
```
https://YOUR_APP_NAME.railway.app
```
(Same as above, but with https://)

### Optional Variable:

**SECURE_SSL_REDIRECT**
```
True
```

---

## Step 6: Deploy

1. Railway automatically starts deploying after you connect the repo
2. You can monitor the deployment in the **"Deployments"** tab
3. Watch the build logs for any errors
4. First deployment takes 3-5 minutes

---

## Step 7: Get Your App URL

1. Go to the **"Settings"** tab of your web service
2. Scroll to **"Domains"** section
3. Click **"Generate Domain"**
4. Railway creates: `your-app-name.railway.app`
5. **IMPORTANT:** Go back to Variables and update:
   - `ALLOWED_HOSTS` = `your-app-name.railway.app`
   - `CSRF_TRUSTED_ORIGINS` = `https://your-app-name.railway.app`
6. Railway will automatically redeploy

---

## Step 8: Create Superuser (Admin Access)

### Option A: Using Railway CLI (Recommended)

1. Install Railway CLI:
   ```powershell
   npm install -g @railway/cli
   ```

2. Login:
   ```powershell
   railway login
   ```

3. Link to your project:
   ```powershell
   railway link
   ```

4. Create superuser:
   ```powershell
   railway run python manage.py createsuperuser
   ```

### Option B: Using Railway Dashboard

1. Go to your web service
2. Click on **"Settings"** tab
3. Under **"Service"**, you might find a shell/console option (if available)
4. Run: `python manage.py createsuperuser`

---

## Step 9: Verify Deployment

Visit your app at `https://your-app-name.railway.app` and test:

- [ ] Homepage loads
- [ ] CSS/static files load correctly
- [ ] Can register a new account
- [ ] Can login/logout
- [ ] Can create a blog post
- [ ] Admin panel works at `/admin`

---

## 🎉 Deployment Complete!

Your Django blog is now live on Railway!

### Continuous Deployment

Every time you push to GitHub, Railway automatically:
1. Pulls the latest code
2. Runs `build.sh` (installs dependencies, runs migrations, collects static files)
3. Restarts your app with the new code

---

## Common Issues & Solutions

### "Bad Request (400)"
- **Fix:** Update `ALLOWED_HOSTS` with your Railway domain

### Static files not loading
- **Fix:** Check that `build.sh` ran successfully in deployment logs
- Ensure WhiteNoise is in `MIDDLEWARE` (already configured)

### Database errors
- **Fix:** Verify PostgreSQL is added and `DATABASE_URL` is auto-set
- Check migrations ran in build logs

### App won't start
- **Fix:** Check deployment logs for errors
- Verify all environment variables are set correctly

---

## Useful Commands

```powershell
# View logs
railway logs

# Run Django commands
railway run python manage.py <command>

# Open your app
railway open

# Check service status
railway status
```

---

## Free Tier Limits

Railway free tier includes:
- **$5 credit per month**
- **500 hours of usage**
- **Sleeps after inactivity** (can be configured)

Monitor your usage in the Railway dashboard to avoid unexpected charges.

---

## Next Steps

- Set up a custom domain (optional)
- Configure media file storage (e.g., AWS S3, Cloudinary)
- Set up automatic backups for your database
- Add monitoring and error tracking

**Your blog is live! 🚀**
