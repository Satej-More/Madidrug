import os
import requests
from dotenv import load_dotenv

load_dotenv()

def probe_quota():
    api_key = os.environ.get("GOOGLE_API_KEY", "").strip()
    models = [
        "gemini-1.5-flash",
        "gemini-1.5-pro",
        "gemini-2.0-flash",
        "gemini-2.0-flash-lite",
        "gemini-2.0-flash-exp"
    ]
    
    for model in models:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
        try:
            r = requests.post(url, json={"contents": [{"parts": [{"text": "Hi"}]}]})
            if r.status_code == 200:
                print(f"WINNER: {model}")
                return
            else:
                print(f"LOUSER: {model} {r.status_code}")
        except Exception as e:
            print(f"ERR: {model} {e}")

if __name__ == "__main__":
    probe_quota()
