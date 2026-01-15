import requests
import json

url = "http://localhost:8001/agent/"
payload = {
    "smiles": "CCO",
    "target": "PROTEIN",
    "question": "What is this molecule?"
}

try:
    response = requests.post(url, json=payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
except Exception as e:
    print(f"Error: {e}")
