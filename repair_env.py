import os

env_path = r"d:\my-p3ai-agents\p3ai-agent\.env"

if not os.path.exists(env_path):
    print("Error: .env not found")
    exit(1)

with open(env_path, 'r') as f:
    lines = f.readlines()

new_lines = []
for line in lines:
    line = line.strip()
    if not line or '=' not in line:
        new_lines.append(line + "\n")
        continue
    
    key, value = line.split('=', 1)
    # Sanitize value: take only the first consecutive string (no spaces/junk)
    # Special handling for seeds which might have == padding
    parts = value.split()
    if parts:
        clean_value = parts[0]
        # Ensure it doesn't have multiple lines or hidden chars
        clean_value = clean_value.strip()
        new_lines.append(f"{key}={clean_value}\n")
    else:
        new_lines.append(f"{key}=\n")

with open(env_path, 'w') as f:
    f.writelines(new_lines)

print("✅ .env file sanitized successfully!")
for line in new_lines:
    if '=' in line:
        k, v = line.split('=', 1)
        print(f"Fixed {k}: length {len(v.strip())}")
