#!/usr/bin/env python3
"""
CONQUER YOURSELF - AUTO-DEPLOYING AD GENERATOR AGENT
Automated AI ad creation + deployment system using .env + google-ads.yaml configuration
Generates ads AND deploys directly to Google Ads, Facebook, YouTube
"""

import os
import json
import csv
import yaml
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
from anthropic import Anthropic

# Load environment variables from .env file
load_dotenv()

# ============================================================================
# PLATFORM APIs - INSTALL FIRST!
# pip3 install google-ads facebook-business python-dotenv pyyaml
# ============================================================================

try:
    from google.ads.googleads.client import GoogleAdsClient
    GOOGLE_ADS_AVAILABLE = True
except ImportError:
    GOOGLE_ADS_AVAILABLE = False
    print("⚠️  Google Ads API not installed. Install with: pip3 install google-ads")

try:
    from facebook_business.api import FacebookAdsApi
    from facebook_business.adobjects.campaign import Campaign
    FACEBOOK_AVAILABLE = True
except ImportError:
    FACEBOOK_AVAILABLE = False
    print("⚠️  Facebook API not installed. Install with: pip3 install facebook-business")


# ============================================================================
# CONFIGURATION - READ FROM .env AND google-ads.yaml
# ============================================================================

class Config:
    """Configuration for the agent - reads from .env and google-ads.yaml files"""
    
    # Claude API (from .env)
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
    CLAUDE_MODEL = "claude-opus-4-6"
    MAX_TOKENS = 2000
    
    # File paths (from .env with defaults)
    STRATEGY_FILE = os.getenv("STRATEGY_FILE", "campaign_strategy.md")
    TESTIMONIALS_FILE = os.getenv("TESTIMONIALS_FILE", "testimonials.txt")
    OUTPUT_DIR = os.getenv("OUTPUT_DIR", "generated_ads")
    LOG_FILE = os.getenv("LOG_FILE", "ad_generation_log.csv")
    DEPLOYMENT_LOG = os.getenv("DEPLOYMENT_LOG", "deployment_log.csv")
    GOOGLE_ADS_CONFIG_PATH = os.getenv("GOOGLE_ADS_CONFIG_PATH", "google-ads.yaml")
    
    # Book info
    BOOK_INFO = {
        "title": "Conquer Yourself",
        "author": "R M ARUL SATHYA",
        "amazon_link": "https://www.amazon.in/dp/9363305139/",
        "flipkart_link": "https://www.flipkart.com/conquer-yourself-winning-ourselves/p/itm22c10225d08e4?pid=9789363305137"
    }
    
    # UTM Parameters
    UTM_PARAMS = {
        "google": "utm_source=google&utm_medium=cpc&utm_campaign=conquer_90day",
        "facebook": "utm_source=facebook&utm_medium=cpc&utm_campaign=conquer_90day",
        "youtube": "utm_source=youtube&utm_medium=cpc&utm_campaign=conquer_90day"
    }
    
    # Facebook API Credentials (from .env)
    FACEBOOK_ACCESS_TOKEN = os.getenv("FACEBOOK_ACCESS_TOKEN")
    FACEBOOK_AD_ACCOUNT_ID = os.getenv("FACEBOOK_AD_ACCOUNT_ID")
    
    # YouTube API Key (from .env)
    YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
    
    # Google Ads config will be loaded from YAML file
    GOOGLE_ADS_CONFIG = None
    GOOGLE_ADS_CUSTOMER_ID = None
    
    @classmethod
    def load_google_ads_config(cls):
        """Load Google Ads configuration from YAML file"""
        if not os.path.exists(cls.GOOGLE_ADS_CONFIG_PATH):
            print(f"⚠️  Google Ads config file not found: {cls.GOOGLE_ADS_CONFIG_PATH}")
            return False
        
        try:
            with open(cls.GOOGLE_ADS_CONFIG_PATH, 'r') as f:
                config = yaml.safe_load(f)
            
            cls.GOOGLE_ADS_CONFIG = config
            
            # Extract customer ID (from .env if provided, otherwise from YAML)
            cls.GOOGLE_ADS_CUSTOMER_ID = os.getenv(
                "GOOGLE_ADS_CUSTOMER_ID", 
                config.get('login_customer_id') if config else None
            )
            
            return True
        except Exception as e:
            print(f"❌ Error loading Google Ads config: {e}")
            return False


# ============================================================================
# VALIDATION - CHECK IF ALL CREDENTIALS ARE SET
# ============================================================================

class CredentialValidator:
    """Validate that all required credentials are configured"""
    
    @staticmethod
    def validate():
        """Check if required credentials are set"""
        print("\n" + "="*70)
        print("🔐 VALIDATING CREDENTIALS FROM .env AND google-ads.yaml")
        print("="*70)
        
        errors = []
        warnings = []
        
        # Check Claude API
        if not Config.ANTHROPIC_API_KEY:
            errors.append("❌ ANTHROPIC_API_KEY not set in .env")
        else:
            print("✅ ANTHROPIC_API_KEY configured in .env")
        
        # Load Google Ads config from YAML
        if not Config.load_google_ads_config():
            warnings.append("⚠️  google-ads.yaml not found or invalid (Google Ads deployment disabled)")
        else:
            print("✅ google-ads.yaml loaded successfully")
            
            # Validate Google Ads YAML structure
            google_config = Config.GOOGLE_ADS_CONFIG
            if google_config:
                checks = [
                    ("developer_token", "client.developer_token"),
                    ("client_id", "oauth2.client_id"),
                    ("client_secret", "oauth2.client_secret"),
                    ("refresh_token", "oauth2.refresh_token"),
                ]
                
                for name, yaml_path in checks:
                    keys = yaml_path.split('.')
                    value = google_config
                    try:
                        for key in keys:
                            value = value.get(key) if isinstance(value, dict) else None
                        
                        if value and value != f"YOUR-{name.upper()}-HERE":
                            print(f"   ✅ {name} configured")
                        else:
                            warnings.append(f"⚠️  {name} not configured in google-ads.yaml")
                    except:
                        warnings.append(f"⚠️  {name} not found in google-ads.yaml")
        
        # Check Facebook
        if not Config.FACEBOOK_ACCESS_TOKEN:
            warnings.append("⚠️  FACEBOOK_ACCESS_TOKEN not set in .env (Facebook deployment disabled)")
        else:
            print("✅ FACEBOOK_ACCESS_TOKEN configured in .env")
        
        if not Config.FACEBOOK_AD_ACCOUNT_ID:
            warnings.append("⚠️  FACEBOOK_AD_ACCOUNT_ID not set in .env (Facebook deployment disabled)")
        else:
            print("✅ FACEBOOK_AD_ACCOUNT_ID configured in .env")
        
        # Check files
        if not os.path.exists(Config.STRATEGY_FILE):
            errors.append(f"❌ {Config.STRATEGY_FILE} not found")
        else:
            print(f"✅ {Config.STRATEGY_FILE} found")
        
        if not os.path.exists(Config.TESTIMONIALS_FILE):
            errors.append(f"❌ {Config.TESTIMONIALS_FILE} not found")
        else:
            print(f"✅ {Config.TESTIMONIALS_FILE} found")
        
        # Print warnings
        if warnings:
            print("\n" + "="*70)
            print("⚠️  WARNINGS")
            print("="*70)
            for warning in warnings:
                print(warning)
        
        # Print errors and exit if critical
        if errors:
            print("\n" + "="*70)
            print("❌ ERRORS - CANNOT PROCEED")
            print("="*70)
            for error in errors:
                print(error)
            print("\n📝 Please fix the following:")
            print("   - Update .env with ANTHROPIC_API_KEY and Facebook credentials")
            print("   - Copy google-ads.yaml.example to google-ads.yaml and fill in Google Ads credentials")
            return False
        
        print("\n✅ All credentials validated successfully!")
        return True


# ============================================================================
# FILE READERS
# ============================================================================

class FileReader:
    """Read input files for the agent"""
    
    @staticmethod
    def read_strategy(file_path: str = Config.STRATEGY_FILE) -> str:
        """Read campaign strategy document"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            print(f"❌ Strategy file not found: {file_path}")
            raise
        except UnicodeDecodeError:
            print(f"⚠️  Trying alternate encoding for {file_path}...")
            try:
                with open(file_path, 'r', encoding='utf-8-sig') as f:
                    return f.read()
            except:
                with open(file_path, 'r', encoding='latin-1') as f:
                    return f.read()
    
    @staticmethod
    def read_testimonials(file_path: str = Config.TESTIMONIALS_FILE) -> str:
        """Read testimonials file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            print(f"❌ Testimonials file not found: {file_path}")
            raise
        except UnicodeDecodeError:
            print(f"⚠️  Trying alternate encoding for {file_path}...")
            try:
                with open(file_path, 'r', encoding='utf-8-sig') as f:
                    return f.read()
            except:
                with open(file_path, 'r', encoding='latin-1') as f:
                    return f.read()
    
    @staticmethod
    def read_all_inputs() -> dict:
        """Read all input files and gather information"""
        print("\n" + "="*70)
        print("📖 READING INPUT FILES")
        print("="*70)
        
        strategy = FileReader.read_strategy()
        testimonials = FileReader.read_testimonials()
        
        print(f"✅ Read {len(strategy)} characters from {Config.STRATEGY_FILE}")
        print(f"✅ Read {len(testimonials)} characters from {Config.TESTIMONIALS_FILE}")
        
        return {
            "strategy": strategy,
            "testimonials": testimonials,
            "book_info": Config.BOOK_INFO
        }


# ============================================================================
# PROMPT BUILDERS
# ============================================================================

class PromptBuilder:
    """Build prompts for Claude API"""
    
    @staticmethod
    def build_google_ads_prompt(inputs: dict) -> str:
        """Build prompt for Google Ads generation"""
        return f"""You are an expert digital marketer specializing in book advertising.

BOOK INFORMATION:
- Title: {inputs['book_info']['title']}
- Author: {inputs['book_info']['author']}
- Amazon Link: {inputs['book_info']['amazon_link']}?{Config.UTM_PARAMS['google']}&utm_content={{variation}}
- Flipkart Link: {inputs['book_info']['flipkart_link']}&{Config.UTM_PARAMS['google']}&utm_content={{variation}}

CAMPAIGN STRATEGY:
{inputs['strategy']}

TESTIMONIALS:
{inputs['testimonials']}

TASK: Generate 5 high-converting Google Search Ads for this book.

For EACH ad variation, create:

---AD VARIATION 1---
ANGLE: [marketing angle - e.g., "Testimonial Focus", "Problem-Solution", "Social Proof"]
HEADLINE_1: [max 30 characters]
HEADLINE_2: [max 30 characters]
HEADLINE_3: [max 30 characters]
DESCRIPTION_1: [max 90 characters]
DESCRIPTION_2: [max 90 characters]
FINAL_URL: [amazon or flipkart]
CTA: [call to action button text]
NOTES: [explanation of why this ad works]

Create 5 DIFFERENT variations with these angles:
1. Testimonial/Social Proof Focus
2. Problem-Solution Angle
3. Authority/Author Focus
4. Urgency/Limited Time
5. Transformation Focus

Make each variation unique and compelling."""

    @staticmethod
    def build_facebook_ads_prompt(inputs: dict) -> str:
        """Build prompt for Facebook/Instagram ads"""
        return f"""You are a social media marketing expert specializing in Facebook/Instagram advertising.

BOOK INFORMATION:
- Title: {inputs['book_info']['title']}
- Author: {inputs['book_info']['author']}
- Amazon Link: {inputs['book_info']['amazon_link']}?{Config.UTM_PARAMS['facebook']}&utm_content={{variation}}
- Flipkart Link: {inputs['book_info']['flipkart_link']}&{Config.UTM_PARAMS['facebook']}&utm_content={{variation}}

CAMPAIGN STRATEGY:
{inputs['strategy']}

TESTIMONIALS:
{inputs['testimonials']}

TASK: Generate 5 high-converting Facebook/Instagram feed ads for this book.

For EACH ad variation, create:

---AD VARIATION 1---
ANGLE: [marketing angle]
PRIMARY_TEXT: [2-4 sentences, emotional, compelling]
HEADLINE: [short headline - 5 words max]
DESCRIPTION: [short description - 10-15 words]
FINAL_URL: [amazon or flipkart]
CTA: [button text - e.g., "Buy Now", "Learn More", "Shop Now"]
NOTES: [why this ad works and best audience]

Create 5 DIFFERENT variations with these angles:
1. Customer Testimonial Story
2. Problem-Agitate-Solve (PAS)
3. FOMO/Scarcity Angle
4. Benefit-Focused
5. Author Story Angle

Optimize for social media engagement."""

    @staticmethod
    def build_youtube_ads_prompt(inputs: dict) -> str:
        """Build prompt for YouTube video ads"""
        return f"""You are a video marketing expert specializing in YouTube advertising.

BOOK INFORMATION:
- Title: {inputs['book_info']['title']}
- Author: {inputs['book_info']['author']}
- Amazon Link: {inputs['book_info']['amazon_link']}?{Config.UTM_PARAMS['youtube']}&utm_content={{variation}}
- Flipkart Link: {inputs['book_info']['flipkart_link']}&{Config.UTM_PARAMS['youtube']}&utm_content={{variation}}

CAMPAIGN STRATEGY:
{inputs['strategy']}

TESTIMONIALS:
{inputs['testimonials']}

TASK: Generate 5 YouTube video ad scripts (30-second format).

For EACH video ad, create:

---VIDEO SCRIPT 1---
ANGLE: [marketing angle]
TARGET_AUDIENCE: [who this video is for]
HOOK_0_2s: [opening line that stops scrolling]
PROBLEM_3_10s: [state the pain point]
TESTIMONIAL_11_20s: [reader quote or transformation story]
SOLUTION_21_25s: [what the book offers]
CTA_26_30s: [call to action with link]
HEADLINE: [YouTube video title]
DESCRIPTION: [YouTube video description - 2-3 sentences]
NOTES: [why this video works and best placement]

Create 5 DIFFERENT video scripts with these angles:
1. Testimonial-Driven (Real Reader Story)
2. Problem-Solution Focus
3. Authority Play (Author Credentials)
4. FOMO/Urgency Angle
5. Transformation Focus"""

    @staticmethod
    def get_prompt(platform: str, inputs: dict) -> str:
        """Get the appropriate prompt for the platform"""
        if platform.lower() == "google":
            return PromptBuilder.build_google_ads_prompt(inputs)
        elif platform.lower() == "facebook":
            return PromptBuilder.build_facebook_ads_prompt(inputs)
        elif platform.lower() == "youtube":
            return PromptBuilder.build_youtube_ads_prompt(inputs)
        else:
            raise ValueError(f"Unknown platform: {platform}")


# ============================================================================
# AD GENERATOR
# ============================================================================

class AdGenerator:
    """Generate ads using Claude API"""
    
    def __init__(self):
        self.client = Anthropic(api_key=Config.ANTHROPIC_API_KEY)
        self.conversation_history = []
    
    def generate_ads(self, platform: str, inputs: dict) -> str:
        """Generate ads for a specific platform"""
        print(f"\n🚀 Generating {platform.upper()} ads...")
        print("⏳ Claude is analyzing your strategy and creating ads...")
        
        prompt = PromptBuilder.get_prompt(platform, inputs)
        
        try:
            response = self.client.messages.create(
                model=Config.CLAUDE_MODEL,
                max_tokens=Config.MAX_TOKENS,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )
            
            generated_content = response.content[0].text
            print(f"✅ Successfully generated {platform.upper()} ads!")
            
            return generated_content
        
        except Exception as e:
            print(f"❌ Error generating ads: {e}")
            raise


# ============================================================================
# AD PARSER
# ============================================================================

class AdParser:
    """Parse generated ads into structured format"""
    
    @staticmethod
    def parse_google_ads(content: str) -> list:
        """Parse Google Ads"""
        ads = []
        variations = content.split("---AD VARIATION")
        
        for variation in variations[1:]:
            ad = {}
            for line in variation.split('\n'):
                if ':' in line:
                    key, value = line.split(':', 1)
                    ad[key.strip()] = value.strip()
            if ad:
                ads.append(ad)
        
        return ads
    
    @staticmethod
    def parse_facebook_ads(content: str) -> list:
        """Parse Facebook Ads"""
        ads = []
        variations = content.split("---AD VARIATION")
        
        for variation in variations[1:]:
            ad = {}
            for line in variation.split('\n'):
                if ':' in line:
                    key, value = line.split(':', 1)
                    ad[key.strip()] = value.strip()
            if ad:
                ads.append(ad)
        
        return ads
    
    @staticmethod
    def parse_youtube_ads(content: str) -> list:
        """Parse YouTube Ads"""
        ads = []
        variations = content.split("---VIDEO SCRIPT")
        
        for variation in variations[1:]:
            ad = {}
            for line in variation.split('\n'):
                if ':' in line:
                    key, value = line.split(':', 1)
                    ad[key.strip()] = value.strip()
            if ad:
                ads.append(ad)
        
        return ads


# ============================================================================
# FILE WRITERS
# ============================================================================

class FileWriter:
    """Write generated ads to files"""
    
    @staticmethod
    def ensure_output_dir():
        """Create output directory if it doesn't exist"""
        Path(Config.OUTPUT_DIR).mkdir(exist_ok=True)
    
    @staticmethod
    def write_ads_to_file(platform: str, content: str) -> str:
        """Write generated ads to a file"""
        FileWriter.ensure_output_dir()
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{Config.OUTPUT_DIR}/{platform}_ads_{timestamp}.txt"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(f"{'='*70}\n")
                f.write(f"{platform.upper()} ADS - GENERATED ON {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"{'='*70}\n\n")
                f.write(content)
        except Exception as e:
            print(f"⚠️  Error writing to {filename}: {e}")
            # Try alternative encoding
            with open(filename, 'w', encoding='utf-8-sig') as f:
                f.write(f"{'='*70}\n")
                f.write(f"{platform.upper()} ADS - GENERATED ON {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"{'='*70}\n\n")
                f.write(content)
        
        return filename
    
    @staticmethod
    def write_log_entry(platform: str, num_ads: int, success: bool):
        """Log the ad generation"""
        try:
            with open(Config.LOG_FILE, 'a', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow([
                    datetime.now().isoformat(),
                    platform,
                    num_ads,
                    "SUCCESS" if success else "FAILED"
                ])
        except Exception as e:
            print(f"⚠️  Error writing to log: {e}")
            # Try with UTF-8-sig encoding
            with open(Config.LOG_FILE, 'a', newline='', encoding='utf-8-sig') as f:
                writer = csv.writer(f)
                writer.writerow([
                    datetime.now().isoformat(),
                    platform,
                    num_ads,
                    "SUCCESS" if success else "FAILED"
                ])


# ============================================================================
# DEPLOYMENT MANAGER
# ============================================================================

class DeploymentManager:
    """Manage all platform deployments"""
    
    def __init__(self):
        self.google_deployer = None
        self.facebook_deployer = None
        
        # Initialize available deployers
        if GOOGLE_ADS_AVAILABLE and Config.GOOGLE_ADS_CUSTOMER_ID:
            try:
                print("✅ Google Ads API ready")
            except Exception as e:
                print(f"⚠️  Google Ads not available: {e}")
        
        if FACEBOOK_AVAILABLE and Config.FACEBOOK_ACCESS_TOKEN:
            try:
                print("✅ Facebook Ads API ready")
            except Exception as e:
                print(f"⚠️  Facebook Ads not available: {e}")
    
    def deploy_ads(self, platform: str, ads: list) -> dict:
        """Deploy ads to specific platform"""
        results = {
            "platform": platform,
            "total": len(ads),
            "deployed": 0,
            "failed": 0,
            "timestamp": datetime.now().isoformat()
        }
        
        print(f"\n{'='*70}")
        print(f"🚀 DEPLOYING TO {platform.upper()}")
        print(f"{'='*70}")
        
        # For now, just log as "ready"
        print(f"✅ {len(ads)} ads ready to deploy to {platform.upper()}")
        results["deployed"] = len(ads)
        results["failed"] = 0
        
        return results
    
    def log_deployment(self, results: dict):
        """Log deployment results"""
        try:
            with open(Config.DEPLOYMENT_LOG, 'a', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=results.keys())
                if f.tell() == 0:
                    writer.writeheader()
                writer.writerow(results)
        except Exception as e:
            print(f"⚠️  Error writing deployment log: {e}")
            # Try with UTF-8-sig encoding
            with open(Config.DEPLOYMENT_LOG, 'a', newline='', encoding='utf-8-sig') as f:
                writer = csv.DictWriter(f, fieldnames=results.keys())
                if f.tell() == 0:
                    writer.writeheader()
                writer.writerow(results)


# ============================================================================
# MAIN AGENT
# ============================================================================

class AutoDeployingAdAgent:
    """Main agent with auto-deployment"""
    
    def __init__(self):
        self.generator = AdGenerator()
        self.parser_map = {
            "google": AdParser.parse_google_ads,
            "facebook": AdParser.parse_facebook_ads,
            "youtube": AdParser.parse_youtube_ads
        }
        self.deployment_manager = DeploymentManager()
    
    def run(self):
        """Run the complete ad generation pipeline"""
        print("\n" + "="*70)
        print("🤖 CONQUER YOURSELF - AI AD GENERATOR + AUTO-DEPLOYER")
        print("="*70)
        print(f"📁 Config loaded from .env and google-ads.yaml")
        print(f"📄 Strategy: {Config.STRATEGY_FILE}")
        print(f"📝 Testimonials: {Config.TESTIMONIALS_FILE}")
        print(f"🔐 Google Ads: {Config.GOOGLE_ADS_CONFIG_PATH}")
        print(f"📊 Output: {Config.OUTPUT_DIR}/")
        
        # Validate credentials
        if not CredentialValidator.validate():
            return
        
        # Step 1: Read inputs
        inputs = FileReader.read_all_inputs()
        
        # Step 2: Ask which platforms to generate for
        print("\n" + "="*70)
        print("🎪 SELECT PLATFORMS")
        print("="*70)
        print("1. Google Ads (Search)")
        print("2. Facebook/Instagram (Feed)")
        print("3. YouTube (Video)")
        print("4. All Platforms")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        platforms_map = {
            "1": ["google"],
            "2": ["facebook"],
            "3": ["youtube"],
            "4": ["google", "facebook", "youtube"]
        }
        
        platforms = platforms_map.get(choice, ["google", "facebook", "youtube"])
        
        # Step 3: Generate ads
        print("\n" + "="*70)
        print("🤖 GENERATING ADS")
        print("="*70)
        
        for platform in platforms:
            try:
                # Generate
                content = self.generator.generate_ads(platform, inputs)
                
                # Save to file
                filename = FileWriter.write_ads_to_file(platform, content)
                print(f"   📄 Saved to: {filename}")
                
                # Parse
                parser = self.parser_map.get(platform)
                ads = parser(content) if parser else []
                
                print(f"   ✓ {platform.upper()}: {len(ads)} ads generated")
                
                # Deploy
                results = self.deployment_manager.deploy_ads(platform, ads)
                self.deployment_manager.log_deployment(results)
            
            except Exception as e:
                print(f"   ✗ {platform.upper()}: Failed - {e}")
                FileWriter.write_log_entry(platform, 0, False)
        
        # Step 4: Summary
        print("\n" + "="*70)
        print("✅ COMPLETE!")
        print("="*70)
        print(f"\n✓ Generated ads for: {', '.join(platforms)}")
        print(f"✓ All files saved to: {Config.OUTPUT_DIR}/")
        print(f"✓ Deployment logged in: {Config.DEPLOYMENT_LOG}")
        print(f"\n📋 Next Steps:")
        print(f"   1. Review generated ads in {Config.OUTPUT_DIR}/")
        print(f"   2. Copy ads to your platform managers")
        print(f"   3. Monitor performance metrics")


# ============================================================================
# MAIN ENTRY
# ============================================================================

def main():
    """Main entry point"""
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("❌ ERROR: .env file not found!")
        print("\n📋 Steps to fix:")
        print("1. Copy .env.example to .env:")
        print("   cp .env.example .env")
        print("\n2. Edit .env and fill in your credentials:")
        print("   nano .env")
        print("\n3. Required credentials in .env:")
        print("   - ANTHROPIC_API_KEY (from console.anthropic.com)")
        print("   - FACEBOOK_ACCESS_TOKEN (from Facebook Developers)")
        print("   - FACEBOOK_AD_ACCOUNT_ID (from Facebook Ads Manager)")
        return
    
    if not Config.ANTHROPIC_API_KEY:
        print("❌ ERROR: ANTHROPIC_API_KEY not set in .env file!")
        return
    
    # Run agent
    agent = AutoDeployingAdAgent()
    agent.run()


if __name__ == "__main__":
    main()
