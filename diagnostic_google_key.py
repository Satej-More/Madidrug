import os
import requests
from dotenv import load_dotenv

# Clear env before loading to be absolutely sure
if "GOOGLE_API_KEY" in os.environ:
    del os.environ["GOOGLE_API_KEY"]

load_dotenv()

def diagnostic():
    api_key_raw = os.environ.get("GOOGLE_API_KEY", "")
    print(f"Key loaded from .env. Length: {len(api_key_raw)}")
    print(f"Key starts with: '{api_key_raw[:10]}'")
    print(f"Key ends with:   '{api_key_raw[-10:]}'")
    
    # Check for hidden characters
    if any(c for c in api_key_raw if ord(c) < 32):
        print("⚠️ Warning: Hidden control characters (like \r or \n) detected in key!")
        print(f"Character codes: {[ord(c) for c in api_key_raw]}")

    api_key = api_key_raw.strip()
    
    # Try direct generation call
    print("\nAttempting direct generation call to gemini-1.5-flash...")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key}"
    payload = {
        "contents": [{"parts": [{"text": "Say hello"}]}]
    }
    
    try:
        response = requests.post(url, json=payload)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("✅ Generation Success!")
            print(f"Response: {response.json().get('candidates', [{}])[0].get('content', {}).get('parts', [{}])[0].get('text', '')}")
        else:
            print(f"❌ Generation Failed")
            print(f"Error details: {response.text}")
    except Exception as e:
        print(f"❌ Connection error: {e}")

if __name__ == "__main__":
    diagnostic()
