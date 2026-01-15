"""
Quick test script to verify Google API setup
Run this to make sure everything is configured correctly
"""

from dotenv import load_dotenv
import os

load_dotenv()

print("=" * 60)
print("🔍 P3 AI Agent - Google API Configuration Check")
print("=" * 60)

# Check environment variables
print("\n📋 Checking Environment Variables...")

required_vars = {
    "GOOGLE_API_KEY": "Google Gemini API",
    "TAVILY_API_KEY": "Tavily Search API (optional for agent1)",
    "AGENT1_SEED": "P3 Agent 1 Seed",
    "AGENT2_SEED": "P3 Agent 2 Seed"
}

all_good = True

for var, description in required_vars.items():
    value = os.environ.get(var)
    if value and value != f"your-{var.lower().replace('_', '-')}-here":
        print(f"  ✅ {var}: Configured")
    else:
        print(f"  ❌ {var}: Missing or not configured")
        print(f"     → {description}")
        all_good = False

# Check Python packages
print("\n📦 Checking Python Packages...")

try:
    from langchain_google_genai import ChatGoogleGenerativeAI
    print("  ✅ langchain-google-genai: Installed")
except ImportError:
    print("  ❌ langchain-google-genai: Not installed")
    print("     → Run: pip install langchain-google-genai")
    all_good = False

try:
    from madidrug_agent.agent import ZyndAIAgent
    print("  ✅ zyndai-agent: Installed")
except ImportError:
    print("  ❌ zyndai-agent: Not installed")
    print("     → Run: pip install zyndai-agent")
    all_good = False

try:
    from langchain_community.tools.tavily_search import TavilySearchResults
    print("  ✅ langchain-community: Installed")
except ImportError:
    print("  ❌ langchain-community: Not installed")
    all_good = False

# Check identity credential files
print("\n🔐 Checking Identity Credential Files...")

credential_files = [
    "examples/identity/identity_credential1.json",
    "examples/identity/identity_credential2.json"
]

for cred_file in credential_files:
    if os.path.exists(cred_file):
        print(f"  ✅ {cred_file}: Found")
    else:
        print(f"  ❌ {cred_file}: Not found")
        print(f"     → Download from dashboard.zynd.ai")
        all_good = False

# Test Google API connection
print("\n🌐 Testing Google API Connection...")

if os.environ.get("GOOGLE_API_KEY") and os.environ.get("GOOGLE_API_KEY") != "your-google-api-key-here":
    try:
        from langchain_google_genai import ChatGoogleGenerativeAI
        
        llm = ChatGoogleGenerativeAI(
            model="gemini-1.5-flash",
            temperature=0,
            google_api_key=os.environ["GOOGLE_API_KEY"]
        )
        
        # Try a simple test
        response = llm.invoke("Say 'Hello from Gemini!' and nothing else.")
        print(f"  ✅ Google API: Working!")
        print(f"     Response: {response.content}")
        
    except Exception as e:
        print(f"  ❌ Google API: Error")
        print(f"     Error: {str(e)}")
        all_good = False
else:
    print("  ⚠️  Skipping API test (GOOGLE_API_KEY not configured)")

# Final summary
print("\n" + "=" * 60)
if all_good:
    print("✅ ALL CHECKS PASSED!")
    print("\nYou're ready to run your agents:")
    print("  python examples/agent1_google.py")
    print("  python examples/agent2_google.py")
else:
    print("❌ SOME CHECKS FAILED")
    print("\nPlease fix the issues above before running agents.")
    print("See GOOGLE_API_SETUP.md for detailed setup instructions.")

print("=" * 60)
