
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
try:
    genai.configure(api_key=os.environ["GOOGLE_API_KEY"])
    
    with open("models_found.txt", "w", encoding="utf-8") as f:
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                if 'flash' in m.name or 'pro' in m.name:
                    f.write(m.name + "\n")
except Exception as e:
    with open("models_found.txt", "w") as f:
        f.write(f"Error: {e}")
