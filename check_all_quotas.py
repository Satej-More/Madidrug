import os
import requests
from dotenv import load_dotenv

load_dotenv()

def check_all():
    api_key = os.environ.get("GOOGLE_API_KEY", "").strip()
    # List of models from their text file
    models = [
        "gemini-2.5-flash",
        "gemini-2.0-flash",
        "gemini-2.0-flash-lite",
        "gemini-2.0-flash-exp",
        "gemini-pro-latest"
    ]
    for m in models:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={api_key}"
        r = requests.post(url, json={"contents": [{"parts": [{"text": "Hi"}]}]})
        print(f"--- {m} ---")
        if r.status_code == 200:
            print("WORKING!!!")
            return m
        else:
            data = r.json()
            error = data.get("error", {})
            msg = error.get("message", "")
            print(f"Status: {r.status_code}")
            if "limit: 20" in msg:
                print("Daily 20/20 Limit Hit.")
            elif m == "gemini-2.5-flash":
                print(msg)
            else:
                print(msg[:100])
    return None

if __name__ == "__main__":
    check_all()
