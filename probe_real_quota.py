import os
import requests
from dotenv import load_dotenv

load_dotenv()

def probe_quota():
    api_key = os.environ.get("GOOGLE_API_KEY", "").strip()
    models = [
        "gemini-2.0-flash",
        "gemini-2.0-flash-lite",
        "gemini-1.5-flash",
        "gemini-1.5-flash-8b",
        "gemini-1.5-pro",
        "gemini-flash-latest"
    ]
    
    for model in models:
        print(f"--- Probing {model} ---")
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
        payload = {
            "contents": [{"parts": [{"text": "Say hi"}]}]
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                print(f"✅ {model} WORKS!")
                return model
            else:
                print(f"❌ {model} failed: {response.status_code}")
                print(response.text)
        except Exception as e:
            print(f"Error {model}: {e}")
    return None

if __name__ == "__main__":
    probe_quota()
