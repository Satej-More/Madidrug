import os
import requests
from dotenv import load_dotenv

load_dotenv()

def list_detailed_models():
    api_key = os.environ.get("GOOGLE_API_KEY", "").strip()
    if not api_key:
        print("Error: No API Key")
        return

    url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            models = data.get('models', [])
            print(f"Total models found: {len(models)}")
            for m in models:
                name = m.get('name')
                methods = m.get('supportedGenerationMethods', [])
                if 'generateContent' in methods:
                    print(f"✅ {name}")
                else:
                    print(f"   {name}")
        else:
            print(f"Error {response.status_code}: {response.text}")
    except Exception as e:
        print(f"Connection error: {e}")

if __name__ == "__main__":
    list_detailed_models()
