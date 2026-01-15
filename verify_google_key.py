import os
import requests
from dotenv import load_dotenv

load_dotenv()

def verify_key():
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        print("❌ Error: GOOGLE_API_KEY not found in .env")
        return

    # Remove any possible whitespace or hidden characters
    api_key = api_key.strip()
    
    print(f"Testing key starting with: {api_key[:10]}...")
    
    url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            print("✅ Success! The API key is valid and working.")
            models = response.json().get('models', [])
            print(f"Available models: {[m['name'].split('/')[-1] for m in models[:5]]}")
        else:
            print(f"❌ Failed (Status {response.status_code})")
            print(f"Error details: {response.text}")
    except Exception as e:
        print(f"❌ Connection error: {e}")

if __name__ == "__main__":
    verify_key()
