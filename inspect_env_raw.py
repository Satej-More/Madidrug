import os

env_path = r"d:\my-p3ai-agents\p3ai-agent\.env"

def inspect():
    if not os.path.exists(env_path):
        print("Error: .env not found")
        return

    with open(env_path, 'rb') as f:
        data = f.read()
    
    print(f"File size: {len(data)} bytes")
    output = ""
    for b in data:
        if 32 <= b <= 126:
            output += chr(b)
        else:
            output += f"[{b:02X}]"
    print(output)

if __name__ == "__main__":
    inspect()
