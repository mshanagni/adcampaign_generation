# Conquer Yourself - AI Ad Generation Agent

An automated AI-powered system that generates professional ads for Google Ads, Facebook/Instagram, and YouTube using Claude AI and your marketing strategy.

## 🎯 Overview

This project automates the creation of high-converting ads across multiple platforms (Google Ads, Facebook, YouTube) using Claude AI. It reads your campaign strategy and customer testimonials, then generates 5 different ad variations for each platform.

**What it generates:**
- 5 Google Search Ads
- 5 Facebook/Instagram Ads  
- 5 YouTube Video Scripts

**All from:**
- Your marketing strategy document
- Your customer testimonials
- Claude AI analysis

## ✨ Features

- ✅ **Multi-platform support** - Google Ads, Facebook, YouTube
- ✅ **Automated ad generation** - 15 ads in seconds
- ✅ **Configuration-driven** - `.env` + `google-ads.yaml` setup
- ✅ **Windows compatible** - Full UTF-8 encoding support
- ✅ **Production-ready** - Error handling, logging, validation
- ✅ **Daily automation-ready** - Can run on schedule
- ✅ **Credential validation** - Checks all configs before running

## 📦 What's Inside

```
conquer-yourself-ads/
├── auto_deploying_agent_final.py      # Main agent script
├── campaign_strategy.md                # Your marketing plan
├── testimonials.txt                    # Customer reviews
├── .env.example                        # Credentials template
├── google-ads.yaml.example             # Google Ads config template
├── generated_ads/                      # Output folder
│   ├── google_ads_TIMESTAMP.txt
│   ├── facebook_ads_TIMESTAMP.txt
│   └── youtube_ads_TIMESTAMP.txt
├── .gitignore                          # Git ignore for secrets
└── README.md                           # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- pip (Python package manager)
- API credentials (see Setup section)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/conquer-yourself-ads.git
cd conquer-yourself-ads
```

2. **Create configuration files**
```bash
cp .env.example .env
cp google-ads.yaml.example google-ads.yaml
```

3. **Fill in your credentials**
```bash
# Edit .env with your credentials
nano .env

# Edit google-ads.yaml with Google Ads credentials
nano google-ads.yaml
```

4. **Install dependencies**
```bash
pip install anthropic google-ads facebook-business python-dotenv pyyaml
```

5. **Run the agent**
```bash
python auto_deploying_agent_final.py
```

## 🔑 Configuration

### .env File

```env
# Anthropic Claude API (REQUIRED)
ANTHROPIC_API_KEY=sk-ant-YOUR-API-KEY-HERE

# Facebook Ads (Optional but recommended)
FACEBOOK_ACCESS_TOKEN=YOUR-FACEBOOK-TOKEN-HERE
FACEBOOK_AD_ACCOUNT_ID=YOUR-ACCOUNT-ID

# YouTube (Optional)
YOUTUBE_API_KEY=YOUR-YOUTUBE-API-KEY

# File Paths
STRATEGY_FILE=campaign_strategy.md
TESTIMONIALS_FILE=testimonials.txt
OUTPUT_DIR=generated_ads
GOOGLE_ADS_CONFIG_PATH=google-ads.yaml
```

### google-ads.yaml File

```yaml
client:
  developer_token: "YOUR-DEVELOPER-TOKEN-HERE"

oauth2:
  client_id: "YOUR-CLIENT-ID.apps.googleusercontent.com"
  client_secret: "YOUR-CLIENT-SECRET-HERE"
  refresh_token: "YOUR-REFRESH-TOKEN-HERE"

login_customer_id: "YOUR-CUSTOMER-ID"
```

## 📋 Input Files

### campaign_strategy.md
Your marketing strategy including:
- Platform allocation (%)
- Target audience demographics
- Key messages
- Success metrics
- Budget breakdown

### testimonials.txt
Customer reviews including:
- 5-star ratings
- Customer names & locations
- Testimonial text
- Specific benefits mentioned

## 📤 Output

The agent generates 3 files in `generated_ads/`:

### google_ads_TIMESTAMP.txt
```
---AD VARIATION 1---
ANGLE: Testimonial Focus
HEADLINE_1: Conquer Yourself Book
HEADLINE_2: 5-Star Rated Poetry
HEADLINE_3: Personal Growth Guide
DESCRIPTION_1: Transform your mindset with award-winning poetry
DESCRIPTION_2: Join 1000+ readers
FINAL_URL: https://www.amazon.in/dp/9363305139/?utm_source=google...
CTA: Buy Now
NOTES: Social proof angle resonates with target audience
```

### facebook_ads_TIMESTAMP.txt
```
---AD VARIATION 1---
ANGLE: Customer Testimonial
PRIMARY_TEXT: "This book changed my life!" - pavitra, Bangalore
HEADLINE: Conquer Yourself
DESCRIPTION: Award-winning poetry collection
FINAL_URL: https://www.amazon.in/dp/9363305139/?utm_source=facebook...
CTA: Buy Now
NOTES: Emotional appeal with verified social proof
```

### youtube_ads_TIMESTAMP.txt
```
---VIDEO SCRIPT 1---
ANGLE: Testimonial-Driven
HOOK_0_2s: "What if one book could change your perspective?"
PROBLEM_3_10s: "Struggling with self-doubt?"
TESTIMONIAL_11_20s: "This book connected deeply with me"
SOLUTION_21_25s: "Conquer Yourself teaches resilience"
CTA_26_30s: "Get your copy on Amazon"
HEADLINE: Conquer Yourself - Transform Your Mindset
```

## 🔧 Architecture

### Components

1. **Config Manager** - Reads `.env` and `google-ads.yaml`
2. **Credential Validator** - Validates all credentials exist
3. **File Reader** - Reads strategy and testimonials (UTF-8 encoding)
4. **Prompt Builder** - Creates platform-specific prompts
5. **Ad Generator** - Calls Claude API to generate ads
6. **Ad Parser** - Parses Claude's output into structured format
7. **File Writer** - Saves ads to files with UTF-8 encoding
8. **Deployment Manager** - Prepares deployment logs
9. **Main Agent** - Orchestrates entire pipeline

### Data Flow

```
.env + google-ads.yaml
         ↓
   Config Loader
         ↓
Credential Validator (✅ validates all present)
         ↓
Read campaign_strategy.md + testimonials.txt
         ↓
Build platform-specific prompts
         ↓
Call Claude API (3x - Google, Facebook, YouTube)
         ↓
Parse generated ads
         ↓
Save to generated_ads/ folder
         ↓
Log results
         ↓
Done! Ready for deployment
```

## 🛡️ Security

### Keep These Private
- `.env` file - contains API keys
- `google-ads.yaml` - contains OAuth credentials

### Included in Repository
- `.env.example` - template only
- `google-ads.yaml.example` - template only
- `.gitignore` - excludes real credentials

**Never commit real credentials to GitHub!**

## 📊 Expected Output

Running `python auto_deploying_agent_final.py`:

```
🤖 CONQUER YOURSELF - AI AD GENERATOR + AUTO-DEPLOYER
📁 Config loaded from .env and google-ads.yaml
📄 Strategy: campaign_strategy.md
📝 Testimonials: testimonials.txt

🔐 VALIDATING CREDENTIALS
✅ ANTHROPIC_API_KEY configured
✅ google-ads.yaml loaded
✅ campaign_strategy.md found
✅ testimonials.txt found

🎪 SELECT PLATFORMS
1. Google Ads (Search)
2. Facebook/Instagram (Feed)
3. YouTube (Video)
4. All Platforms

Enter your choice (1-4): 4

🤖 GENERATING ADS
🚀 Generating GOOGLE ads...
✅ Successfully generated GOOGLE ads!
   📄 Saved to: generated_ads/google_ads_20240115_143022.txt

🚀 Generating FACEBOOK ads...
✅ Successfully generated FACEBOOK ads!
   📄 Saved to: generated_ads/facebook_ads_20240115_143022.txt

🚀 Generating YOUTUBE ads...
✅ Successfully generated YOUTUBE ads!
   📄 Saved to: generated_ads/youtube_ads_20240115_143022.txt

✅ COMPLETE!
✓ Generated ads for: google, facebook, youtube
✓ All files saved to: generated_ads/
```

## 🔄 Automation

### Run Daily (using cron or Task Scheduler)

**Linux/Mac:**
```bash
# Add to crontab
0 9 * * * cd /path/to/project && python auto_deploying_agent_final.py
```

**Windows (Task Scheduler):**
```
Program: C:\Python311\python.exe
Arguments: C:\path\to\auto_deploying_agent_final.py
Trigger: Daily at 9:00 AM
```

## 🐛 Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'anthropic'`
**Solution:** Install dependencies
```bash
pip install anthropic google-ads facebook-business python-dotenv pyyaml
```

### Issue: `.env` file not found
**Solution:** Create from template
```bash
cp .env.example .env
# Then fill in your credentials
nano .env
```

### Issue: `ANTHROPIC_API_KEY not set`
**Solution:** Check `.env` file has valid key
```bash
# Check .env
cat .env | grep ANTHROPIC_API_KEY
# Should show: ANTHROPIC_API_KEY=sk-ant-...
```

### Issue: `UnicodeDecodeError` on Windows
**Solution:** Agent automatically handles UTF-8 encoding
- Already included in `auto_deploying_agent_final.py`
- Works with fallback encoding support

## 📈 Campaign Details

### Budget Allocation
- **Google Ads:** 50% (₹750/month)
- **Facebook:** 40% (₹600/month)
- **YouTube:** 10% (₹150/month)

### Target Audience
- **Age:** 25-55
- **Interests:** Self-help, personal development, poetry
- **Location:** India

### Success Metrics
- **CTR:** > 1.5% (Google), > 1.2% (Facebook)
- **CPC:** < ₹10
- **ROAS:** > 2.0x
- **CPA:** < ₹150

## 📚 Documentation

Full documentation available in `/docs/`:
- `DEPLOYING_ADS_TO_PLATFORMS.md` - How to deploy ads
- `MONITORING_AND_TRACKING.md` - Track performance
- `SETUP_WITH_YAML_GUIDE.md` - Detailed setup
- `WINDOWS_SETUP_GUIDE.md` - Windows-specific help

## 🤝 Contributing

This project is designed for the "Conquer Yourself" book campaign. Feel free to:
- Fork for your own book/product
- Modify strategies and testimonials
- Extend to additional platforms
- Improve ad generation prompts

## 📝 License

This project is provided as-is. Feel free to use and modify for your own campaigns.

## 👤 Author

Created for the "Conquer Yourself" by R M ARUL SATHYA book campaign.

## 📞 Support

For issues:
1. Check `.env` and `google-ads.yaml` are filled correctly
2. Verify API keys are valid
3. Check internet connection
4. Review error messages in terminal output

## 🚀 Next Steps

1. **Setup:** Follow Quick Start section
2. **Run:** `python auto_deploying_agent_final.py`
3. **Review:** Check generated ads in `generated_ads/` folder
4. **Deploy:** Copy ads to Google Ads, Facebook, YouTube
5. **Track:** Monitor performance daily

---

**Ready to generate ads? Run:**
```bash
python auto_deploying_agent_final.py
```

**Happy marketing!** 🎯
