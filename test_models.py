
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

load_dotenv()

api_key = os.environ.get("GOOGLE_API_KEY")
if not api_key:
    print("No GOOGLE_API_KEY found.")
    exit(1)

models_to_test = [
    "gemini-1.5-flash",
    "gemini-1.5-flash-001",
    "gemini-1.5-flash-latest",
    "gemini-1.5-pro",
    "gemini-pro"
]

print(f"Testing models with API Key: {api_key[:5]}...")

for model_name in models_to_test:
    print(f"\nTesting model: {model_name}")
    try:
        llm = ChatGoogleGenerativeAI(
            model=model_name,
            temperature=0.1,
            google_api_key=api_key
        )
        response = llm.invoke("Hello, are you working?")
        print(f"Success! {model_name} is working.")
        print(f"Response: {response.content}")
        break # Stop after first success
    except Exception as e:
        print(f"Failed: {model_name}")
        print(f"Error: {e}")
