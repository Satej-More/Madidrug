import os
import requests
from dotenv import load_dotenv

load_dotenv()

def probe():
    api_key = os.environ.get("GOOGLE_API_KEY", "").strip()
    m = "models/gemini-2.0-flash-lite"
    url = f"https://generativelanguage.googleapis.com/v1beta/{m}:generateContent?key={api_key}"
    r = requests.post(url, json={"contents": [{"parts": [{"text": "Hi"}]}]})
    print(f"{m} -> {r.status_code}")
    if r.status_code == 200:
        print("✅ SUCCESS!")
    else:
        print(r.text)

if __name__ == "__main__":
    probe()
