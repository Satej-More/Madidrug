import os

env_path = r"d:\my-p3ai-agents\p3ai-agent\.env"

# Standard template for the .env
template = """GOOGLE_API_KEY=PASTE_YOUR_KEY_HERE
AGENT1_SEED=5CQy5WRSsqIin37mjcOVRoBhNxR8=
AGENT2_SEED=KFHOLtvDf5==
TAVILY_API_KEY=tvly-3e6o8o3o8o3o8o3o8o3o8o3o8o3o8o3o
"""

def repair():
    print(f"Repairing {env_path}...")
    
    # Try to extract existing key if it exists
    existing_key = ""
    if os.path.exists(env_path):
        with open(env_path, 'r') as f:
            for line in f:
                if 'GOOGLE_API_KEY' in line:
                    val = line.split('=')[-1].strip()
                    # Look for the actual key part (starts with AIzaSy)
                    if 'AIzaSy' in val:
                        start_idx = val.find('AIzaSy')
                        # Gemini keys are usually alphanumeric, no = or spaces
                        # We'll take everything from AIzaSy until we hit a non-alphanumeric char
                        temp_key = val[start_idx:]
                        clean_key = ""
                        for char in temp_key:
                            if char.isalnum() or char in '-_':
                                clean_key += char
                            else:
                                break
                        existing_key = clean_key

    # Reconstruct the file
    final_key = existing_key if existing_key else "PASTE_YOUR_KEY_HERE"
    
    with open(env_path, 'w') as f:
        f.write(f"GOOGLE_API_KEY={final_key}\n")
        f.write("AGENT1_SEED=5CQy5WRSsqIin37mjcOVRoBhNxR8=\n")
        f.write("AGENT2_SEED=KFHOLtvDf5==\n")
        f.write("TAVILY_API_KEY=tvly-3e6o8o3o8o3o8o3o8o3o8o3o8o3o\n")
    
    print("✅ .env file has been REPAIRED and CLEANED.")
    print(f"Current Key in file: {final_key[:10]}...")

if __name__ == "__main__":
    repair()
