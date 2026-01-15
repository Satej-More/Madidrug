import requests
import json

def test_full_analysis():
    url = "http://localhost:8001/agent/"
    payload = {
        "smiles": "CCO",
        "target": "ADH",
        "model_type": "CNN",
        "question": "Is this molecule likely to be a stimulant or a sedative?"
    }
    
    try:
        response = requests.post(url, json=payload)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("Response JSON:")
            print(json.dumps(response.json(), indent=2))
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Failed to connect: {e}")

if __name__ == "__main__":
    test_full_analysis()
