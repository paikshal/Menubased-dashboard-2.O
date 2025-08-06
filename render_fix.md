# 🔧 Render Deployment Fix Guide

## Common Errors and Solutions:

### 1. ModuleNotFoundError
**Error:** `No module named 'instagrapi'`
**Fix:** ✅ Already fixed in requirements.txt

### 2. Environment Variables
**Error:** `Environment variable not set`
**Fix:** 
- Go to Environment tab
- Click "Add from .env"
- Upload env_for_render.txt

### 3. Build Failed
**Error:** `Build command failed`
**Fix:**
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app_simple:app`

### 4. Port Issues
**Error:** `Port already in use`
**Fix:** ✅ Already fixed in app_simple.py

## Manual Steps:

### Step 1: Check Configuration
- Name: `menu-dashboard-backend`
- Environment: `Python`
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app_simple:app`
- Plan: `Free`

### Step 2: Environment Variables
Add these manually:
```
GMAIL_APP_PASSWORD=your_gmail_app_password_here
GMAIL_ADDRESS=your_email@gmail.com
TWILIO_ACCOUNT_SID=your_twilio_account_sid_here
TWILIO_AUTH_TOKEN=your_twilio_auth_token_here
TWILIO_PHONE_NUMBER=your_twilio_phone_number_here
WHATSAPP_NUMBER=your_whatsapp_number_here
FLASK_ENV=production
DEBUG=False
```

### Step 3: Redeploy
- Click "Manual Deploy"
- Wait for build to complete
- Check logs for any errors

## If Still Having Issues:
1. Delete the service
2. Create new service
3. Use the same configuration
4. Upload env_for_render.txt 