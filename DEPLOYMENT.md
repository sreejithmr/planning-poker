# Planning Poker Deployment Guide

This guide will help you deploy your Planning Poker application to the internet.

## Quick Deploy Options

### Option 1: Render (Recommended - Free Tier)

**Pros**: Free tier, easy setup, automatic HTTPS, good for small teams
**Cons**: Free tier sleeps after inactivity (takes ~30 seconds to wake up)

#### Steps:

1. **Push to GitHub** (if not already):
   ```bash
   cd planning-poker
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   # Create a repo on GitHub and push:
   git remote add origin https://github.com/yourusername/planning-poker.git
   git push -u origin main
   ```

2. **Deploy to Render**:
   - Go to https://render.com
   - Sign up/login with GitHub
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Configure:
     - **Name**: planning-poker
     - **Environment**: Python 3
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `python server.py`
     - **Environment Variables**:
       - Add `ENVIRONMENT` = `production`
   - Click "Create Web Service"

3. **Access your app**:
   - Your app will be at: `https://your-app-name.onrender.com`
   - Share this URL with your team!

---

### Option 2: Railway (Easy - Free $5 credit)

**Pros**: Fast deployments, easy setup, no sleep on free tier
**Cons**: Limited free tier

#### Steps:

1. **Push to GitHub** (see Option 1 if needed)

2. **Deploy to Railway**:
   - Go to https://railway.app
   - Sign up/login with GitHub
   - Click "New Project" → "Deploy from GitHub repo"
   - Select your repository
   - Railway auto-detects Python
   - Add environment variable:
     - `ENVIRONMENT` = `production`
   - Your app deploys automatically!

3. **Access your app**:
   - Click on your service → "Settings" → "Generate Domain"
   - Share the generated URL with your team!

---

### Option 3: Fly.io (Developer-Friendly)

**Pros**: Great free tier, multiple regions, fast
**Cons**: Requires CLI installation

#### Steps:

1. **Install Fly CLI**:
   ```bash
   # Mac
   brew install flyctl

   # Linux
   curl -L https://fly.io/install.sh | sh

   # Windows
   powershell -Command "iwr https://fly.io/install.ps1 -useb | iex"
   ```

2. **Login and launch**:
   ```bash
   cd planning-poker
   flyctl auth signup  # or flyctl auth login
   flyctl launch
   ```

3. **Configure when prompted**:
   - App name: (choose a name)
   - Region: (choose closest to your team)
   - PostgreSQL: No
   - Redis: No

4. **Deploy**:
   ```bash
   flyctl deploy
   ```

5. **Access your app**:
   ```bash
   flyctl open
   ```

---

### Option 4: Heroku (Classic Option)

**Pros**: Well-documented, reliable
**Cons**: No free tier anymore (paid plans start at $5/month)

#### Steps:

1. **Create `Procfile`** (already created for you):
   ```
   web: python server.py
   ```

2. **Install Heroku CLI**:
   ```bash
   # Mac
   brew tap heroku/brew && brew install heroku

   # Other platforms: https://devcenter.heroku.com/articles/heroku-cli
   ```

3. **Deploy**:
   ```bash
   cd planning-poker
   heroku login
   heroku create your-app-name
   git push heroku main
   heroku open
   ```

---

## Quick Testing with ngrok (Temporary)

**Pros**: Instant, no signup, great for quick demos
**Cons**: URL changes each time, temporary only

#### Steps:

1. **Install ngrok**:
   ```bash
   # Mac
   brew install ngrok

   # Or download from: https://ngrok.com/download
   ```

2. **Start your server locally**:
   ```bash
   python server.py
   ```

3. **In another terminal, expose it**:
   ```bash
   ngrok http 5000
   ```

4. **Share the URL**:
   - ngrok will show a URL like: `https://abc123.ngrok.io`
   - Share this with your team (valid until you stop ngrok)

---

## Advanced: AWS/Google Cloud/Azure

For production with custom domain and scaling:

1. **Use a production WSGI server** (already in requirements.txt):
   ```bash
   gunicorn --worker-class eventlet -w 1 server:app
   ```

2. **Set up on cloud platform**:
   - Create a VM (EC2, Compute Engine, Azure VM)
   - Install Python and dependencies
   - Set up nginx as reverse proxy
   - Use systemd for process management
   - Configure SSL with Let's Encrypt

---

## Environment Variables for Production

When deploying, set these environment variables:

- `ENVIRONMENT=production` - Disables debug mode
- `PORT` - Port to run on (usually auto-set by platform)
- `SECRET_KEY` - (optional) Change Flask secret key for security

---

## Important Notes

1. **Session Storage**: Current implementation stores game sessions in memory. They will reset when the server restarts. For production, consider using Redis.

2. **WebSocket Support**: Make sure your hosting platform supports WebSocket connections (all recommended platforms do).

3. **HTTPS**: Most platforms provide HTTPS automatically. This is important for WebSocket connections.

4. **Domain Name**: After deployment, you can add a custom domain through your hosting platform's settings.

---

## Troubleshooting

### App won't start
- Check logs: Most platforms have a "Logs" section
- Verify Python version (3.8+)
- Ensure all requirements are installed

### WebSockets not working
- Ensure platform supports WebSockets (check their docs)
- Verify CORS settings in server.py
- Check if using HTTPS

### App is slow
- Free tiers often have limitations
- Consider upgrading to paid tier
- Check if app is "sleeping" (free tiers often sleep after inactivity)

---

## Recommended Platform by Use Case

- **Quick Demo**: ngrok
- **Small Team (5-10 people)**: Render or Railway
- **Growing Team**: Fly.io or Heroku
- **Enterprise**: AWS/Google Cloud/Azure with load balancer

---

Need help? Check the platform-specific documentation or create an issue!