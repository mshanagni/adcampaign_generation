# AUTO-DEPLOYING AD AGENT - COMPLETE GUIDE
## Generate Ads AND Deploy Them Automatically

---

## 🎯 WHAT THIS DOES

Your agent now:
✅ Generates ads using Claude API
✅ **Automatically deploys to Google Ads**
✅ **Automatically deploys to Facebook/Instagram**
✅ **Automatically deploys to YouTube**
✅ Tracks all deployments in log

**No manual copy-paste needed!**

---

## ⚙️ SETUP (Slightly More Complex, But Worth It!)

### Step 1: Install Additional SDKs

```bash
# Install Google Ads API
pip3 install google-ads

# Install Facebook API
pip3 install facebook-business

# Verify installation
pip3 list | grep -E "google-ads|facebook-business|anthropic"
```

### Step 2: Set Up Google Ads API

#### Get Google Ads Credentials:

1. **Go to:** https://developers.google.com/google-ads/api/docs/client-libs/python/start

2. **Follow these steps:**
   - Enable Google Ads API in Google Cloud Console
   - Create OAuth 2.0 credentials (desktop application)
   - Download credentials as JSON
   - Save as `google-ads.yaml` in your project folder

3. **Or use a configuration file:**

Create `google-ads.yaml`:
```yaml
developer_token: "YOUR_DEVELOPER_TOKEN_HERE"
client_id: "YOUR_CLIENT_ID.apps.googleusercontent.com"
client_secret: "YOUR_CLIENT_SECRET"
refresh_token: "YOUR_REFRESH_TOKEN"
use_proto_plus: true
```

Get these values from:
- Google Cloud Console → Google Ads API → OAuth consent screen
- Create desktop app credentials

#### Set Environment Variables:

```bash
export ANTHROPIC_API_KEY='sk-ant-...'
export GOOGLE_ADS_CUSTOMER_ID='1234567890'  # Your Google Ads customer ID
```

### Step 3: Set Up Facebook Ads API

#### Get Facebook Credentials:

1. **Go to:** https://developers.facebook.com/

2. **Create app:**
   - Go to My Apps → Create App
   - Choose "Business" type
   - Name it "Conquer Yourself Ads"

3. **Get credentials:**
   - Navigate to Settings → Basic
   - Copy your App ID and App Secret
   - Go to Tools → Access Token Tool
   - Generate access token (User Token)

4. **Get Ad Account ID:**
   - Go to Ads Manager (ads.facebook.com)
   - Copy account ID from URL: `act_1234567890`

#### Set Environment Variables:

```bash
export FACEBOOK_ACCESS_TOKEN='YOUR_FACEBOOK_ACCESS_TOKEN'
export FACEBOOK_AD_ACCOUNT_ID='1234567890'  # Without 'act_' prefix
```

### Step 4: Set Up YouTube Ads API

YouTube ads use Google Ads API (already set up above)

```bash
# Already have GOOGLE_ADS_CUSTOMER_ID set? Good!
# YouTube uses the same credentials
```

### Step 5: Verify Everything

```bash
# Check all environment variables are set
echo "ANTHROPIC_API_KEY: $ANTHROPIC_API_KEY"
echo "GOOGLE_ADS_CUSTOMER_ID: $GOOGLE_ADS_CUSTOMER_ID"
echo "FACEBOOK_ACCESS_TOKEN: ${FACEBOOK_ACCESS_TOKEN:0:20}..."
echo "FACEBOOK_AD_ACCOUNT_ID: $FACEBOOK_AD_ACCOUNT_ID"

# Check files exist
ls google-ads.yaml campaign_strategy.md testimonials.txt
```

### Step 6: Test Connection

```bash
# Run the agent in test mode
python3 auto_deploying_agent.py

# Select platform 4 (all)
# Watch it generate AND deploy ads!
```

---

## 📊 HOW AUTO-DEPLOYMENT WORKS

```
┌──────────────────────────────────────┐
│   1. READ STRATEGY & TESTIMONIALS    │
└────────────┬─────────────────────────┘
             │
┌────────────▼─────────────────────────┐
│   2. GENERATE ADS WITH CLAUDE API    │
│   (5 variations per platform)        │
└────────────┬─────────────────────────┘
             │
┌────────────▼─────────────────────────┐
│   3. PARSE AD DATA                   │
│   (Extract headlines, descriptions)  │
└────────────┬─────────────────────────┘
             │
        ┌────┴────┬──────────┬─────────┐
        │          │          │         │
        ▼          ▼          ▼         ▼
    ┌────────┐┌────────┐┌────────┐┌────────┐
    │GOOGLE  ││FACEBOOK││YOUTUBE ││LOG     │
    │APIS    ││APIS    ││APIS    ││RESULTS │
    └────────┘└────────┘└────────┘└────────┘
        │          │          │         │
        └────┬─────┴──────────┴─────────┘
             │
    ┌────────▼──────────────┐
    │  ADS LIVE IN PLATFORMS!  │
    │  (No manual work!)    │
    └──────────────────────┘
```

---

## 🚀 QUICK START WITH AUTO-DEPLOYMENT

```bash
# 1. Set environment variables
export ANTHROPIC_API_KEY='sk-ant-...'
export GOOGLE_ADS_CUSTOMER_ID='1234567890'
export FACEBOOK_ACCESS_TOKEN='YOUR_TOKEN'
export FACEBOOK_AD_ACCOUNT_ID='1234567890'

# 2. Verify setup
python3 -c "import google.ads.googleads; import facebook_business; print('✓ All APIs ready')"

# 3. Run agent
python3 auto_deploying_agent.py

# 4. Select platforms (enter 4 for all)
# 5. Watch it deploy automatically!
```

---

## 📱 DEPLOYMENT OPTIONS

### Option 1: Google Ads Only

```python
# Modify auto_deploying_agent.py
# Comment out Facebook and YouTube initialization
# Or just select "1" when prompted
```

### Option 2: Facebook Only

```python
# Select "2" when prompted
# Or modify script to initialize only Facebook
```

### Option 3: All Platforms

```bash
python3 auto_deploying_agent.py
# Select: 4
# Deploys to all three platforms simultaneously
```

### Option 4: Schedule Auto-Deployment

#### Daily at 9 AM (Mac/Linux):

```bash
# Edit crontab
crontab -e

# Add this line:
0 9 * * * cd /path/to/agent && python3 auto_deploying_agent.py

# Ads generate and deploy automatically every day!
```

#### Weekly at Monday 9 AM:

```bash
crontab -e

# Add this line:
0 9 * * 1 cd /path/to/agent && python3 auto_deploying_agent.py
```

#### Windows Task Scheduler:

1. Open Task Scheduler
2. Create Basic Task
3. Name: "Auto Deploy Ads"
4. Trigger: Daily at 9 AM
5. Action: Run program
   - Program: `C:\Python\python.exe`
   - Arguments: `C:\path\to\auto_deploying_agent.py`
6. Enable "Run with highest privileges"
7. Save

---

## 🔍 MONITORING DEPLOYMENTS

### Check Deployment Log

```bash
cat deployment_log.csv

# Output:
# timestamp,platform,total,deployed,failed
# 2024-01-01T09:00:00,google,5,5,0
# 2024-01-01T09:05:00,facebook,5,5,0
# 2024-01-01T09:10:00,youtube,5,5,0
```

### Real-Time Monitoring

```bash
# Watch deployment as it happens
python3 auto_deploying_agent.py | tee deployment_output.log

# View the output
tail -f deployment_output.log
```

### Check Platforms Directly

**Google Ads:**
- Log in to https://ads.google.com
- Go to Campaigns
- Should see new ads live within 1-2 hours

**Facebook:**
- Log in to https://ads.facebook.com
- Go to Ads Manager
- Should see new ads live within 1-2 hours

**YouTube:**
- Log in to Google Ads
- Go to Campaigns → Video
- Should see new ads live within 1-2 hours

---

## ⚙️ CUSTOMIZING DEPLOYMENT

### Customize for Your Account

Edit the `Config` class in `auto_deploying_agent.py`:

```python
BOOK_INFO = {
    "title": "Conquer Yourself",
    "author": "R M ARUL SATHYA",
    "amazon_link": "YOUR_AMAZON_LINK",
    "flipkart_link": "YOUR_FLIPKART_LINK"
}
```

### Change Ad Budget

Edit the deployment code to set budgets:

```python
# For Google Ads
campaign = {
    "name": "Conquer_Yourself_Campaign",
    "budget_limit_micros": 500000000,  # ₹500
    "status": "ENABLED"
}

# For Facebook
campaign = {
    "name": "Conquer_Yourself_Campaign",
    "daily_budget": 50000,  # ₹500 per day
    "status": "ACTIVE"
}
```

### Change Deployment Schedule

Edit the cron schedule:

```bash
# Every day at 2 PM
0 14 * * * /path/to/script

# Every 6 hours
0 */6 * * * /path/to/script

# Every Monday and Thursday
0 9 * * 1,4 /path/to/script
```

---

## 🐛 TROUBLESHOOTING

### Issue: "google-ads module not found"

**Solution:**
```bash
pip3 install google-ads
pip3 list | grep google-ads
```

### Issue: "Invalid GOOGLE_ADS_CUSTOMER_ID"

**Solution:**
1. Go to Google Ads (ads.google.com)
2. Click on your account at top right
3. Copy the 10-digit number
4. Set: `export GOOGLE_ADS_CUSTOMER_ID='1234567890'`

### Issue: "Facebook API authentication failed"

**Solution:**
```bash
# Verify token and account ID are correct
echo $FACEBOOK_ACCESS_TOKEN
echo $FACEBOOK_AD_ACCOUNT_ID

# Test with curl
curl -X GET "https://graph.facebook.com/v18.0/me?access_token=$FACEBOOK_ACCESS_TOKEN"

# Should return your user info
```

### Issue: "Deployment says success but ads not showing"

**Solution:**
- Ads take 1-2 hours to appear in platforms
- Check platform directly (ads.google.com, ads.facebook.com)
- Make sure account has active payment method
- Check campaign is set to "Active" or "Enabled"
- Check budget is sufficient

### Issue: "Rate limited by platform APIs"

**Solution:**
- Add delays between deployments
- Edit the agent to add `time.sleep(5)` between API calls
- Reduce number of ads per batch

---

## 🔐 SECURITY BEST PRACTICES

### Protect Your Credentials

```bash
# ❌ NEVER commit credentials to GitHub
# ❌ NEVER hardcode tokens in scripts
# ✅ Always use environment variables
# ✅ Use .env files with .gitignore

# Create .env file
cat > .env << EOF
ANTHROPIC_API_KEY='sk-ant-...'
GOOGLE_ADS_CUSTOMER_ID='1234567890'
FACEBOOK_ACCESS_TOKEN='...'
FACEBOOK_AD_ACCOUNT_ID='...'
EOF

# Add to .gitignore
echo ".env" >> .gitignore

# Load environment
source .env

# Or use python-dotenv
pip3 install python-dotenv
```

### Secure Environment Setup

```bash
# 1. Create a dedicated user for automation
sudo useradd -m -s /bin/bash ad-agent

# 2. Store credentials securely
# Option A: Environment variables
# Option B: AWS Secrets Manager
# Option C: Google Cloud Secret Manager
# Option D: HashiCorp Vault

# 3. Run agent with limited permissions
# Don't run as root!
sudo -u ad-agent python3 auto_deploying_agent.py
```

---

## 📈 AUTOMATION SCENARIOS

### Scenario 1: Daily Refresh

```bash
# Update testimonials daily
# Deploy new ad variations daily
# Rotate creative to prevent fatigue

0 9 * * * cd /path && python3 auto_deploying_agent.py
```

### Scenario 2: Weekly Campaign

```bash
# Generate and deploy new ads every Monday
# Pause old ads
# Scale winners from previous week

0 9 * * 1 cd /path && python3 auto_deploying_agent.py
```

### Scenario 3: Performance-Based Deployment

```python
# Advanced: Deploy based on performance metrics
# Check last week's ROAS
# If > 2.0x, increase budget automatically
# If < 1.5x, pause and try new angle

# This requires more code, but possible!
```

---

## 💰 COST BREAKDOWN

### Per Auto-Deployment:

**Claude API:**
- Generate 15 ads (5 per platform): ~$0.04

**Platform APIs:**
- Google Ads: Free (pay for clicks)
- Facebook: Free (pay for impressions)
- YouTube: Free (pay for views)

**Hosting (if cloud-based):**
- AWS Lambda: Free tier covers it
- Google Cloud: Free tier covers it
- Replit: Free tier covers it

**Total Monthly:**
- Daily deployment: $1.20 (Claude) + ad spend
- Weekly deployment: $0.30 (Claude) + ad spend
- Manual deployment: $0 (Claude) + ad spend

---

## ✅ DEPLOYMENT CHECKLIST

Before running auto-deployment:

- [ ] `auto_deploying_agent.py` downloaded
- [ ] `google-ads.yaml` created or SDK installed
- [ ] `campaign_strategy.md` created
- [ ] `testimonials.txt` created
- [ ] All SDKs installed (`pip3 install google-ads facebook-business`)
- [ ] All environment variables set:
  - [ ] `ANTHROPIC_API_KEY`
  - [ ] `GOOGLE_ADS_CUSTOMER_ID`
  - [ ] `FACEBOOK_ACCESS_TOKEN`
  - [ ] `FACEBOOK_AD_ACCOUNT_ID`
- [ ] APIs enabled in cloud consoles
- [ ] Credentials verified (test API calls)
- [ ] Budget configured in accounts
- [ ] Cron job set up (optional)

---

## 🎓 ADVANCED FEATURES

### Add Email Notifications

```python
import smtplib
from email.mime.text import MIMEText

def send_deployment_email(results):
    msg = MIMEText(f"Ads deployed: {results['deployed']}/{results['total']}")
    msg['Subject'] = 'Ad Deployment Report'
    msg['From'] = 'ads@example.com'
    msg['To'] = 'you@example.com'
    
    # Send email
    # ...
```

### Add Slack Notifications

```python
import requests

def notify_slack(message):
    webhook_url = os.getenv("SLACK_WEBHOOK")
    requests.post(webhook_url, json={"text": message})
```

### Add Database Tracking

```python
import sqlite3

db = sqlite3.connect('ads.db')
cursor = db.cursor()
cursor.execute('''
    CREATE TABLE deployments(
        timestamp TEXT,
        platform TEXT,
        deployed INTEGER,
        failed INTEGER
    )
''')
```

### Add Performance Monitoring

```python
# Query Google Ads API to get CTR/CPC
# Auto-pause underperformers (CTR < 1%)
# Auto-scale winners (ROAS > 2.0x)
# Send alerts when metrics drop
```

---

## 🎉 YOU NOW HAVE

✅ AI agent that generates ads
✅ Auto-deploys to Google Ads
✅ Auto-deploys to Facebook
✅ Auto-deploys to YouTube
✅ Can schedule daily/weekly
✅ Tracks all deployments
✅ Minimal manual work

**From Now On:**
- Update testimonials in `.txt` file
- Run agent OR it runs on schedule
- Ads automatically appear in platforms
- No copy-paste needed
- No manual creation needed

---

## 🚀 NEXT STEPS

1. **Get API credentials** (Google, Facebook)
2. **Set environment variables**
3. **Run agent:** `python3 auto_deploying_agent.py`
4. **Check platforms** within 1-2 hours
5. **Schedule automation** (optional but recommended)
6. **Monitor** deployment logs

---

## 📞 API DOCUMENTATION

- **Google Ads API:** https://developers.google.com/google-ads/api
- **Facebook Marketing API:** https://developers.facebook.com/docs/marketing-api
- **YouTube (via Google Ads):** https://developers.google.com/google-ads/api/docs/start
- **Anthropic Claude API:** https://console.anthropic.com

**Everything you need is included. Good luck! 🚀**
