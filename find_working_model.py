import os
import requests
from dotenv import load_dotenv

load_dotenv()

def find_working_model():
    api_key = os.environ.get("GOOGLE_API_KEY", "").strip()
    if not api_key:
        print("Error: No API Key")
        return

    models_to_test = [
        "gemini-1.5-flash",
        "gemini-1.5-flash-8b",
        "gemini-1.5-pro",
        "gemini-2.0-flash-exp"
    ]
    
    for model_name in models_to_test:
        print(f"\n--- Testing {model_name} ---")
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={api_key}"
        payload = {"contents": [{"parts": [{"text": "hi"}]}]}
        
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                print(f"✅ {model_name} is WORKING!")
                return model_name
            elif response.status_code == 429:
                print(f"❌ {model_name} hit QUOTA (429).")
                if "limit: 0" in response.text:
                    print("   (Limit is reported as 0)")
            elif response.status_code == 404:
                print(f"❌ {model_name} NOT FOUND (404).")
            else:
                print(f"❌ {model_name} failed with {response.status_code}: {response.text[:100]}...")
        except Exception as e:
            print(f"❌ Error testing {model_name}: {e}")
    
    return None

if __name__ == "__main__":
    find_working_model()
