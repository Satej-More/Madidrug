# How to Run MedDrug AI

Follow these steps to start both the AI Backend and the Web Frontend.

## 1. Environment Check
Ensure your `.env` file in the root directory (`d:\my-p3ai-agents\p3ai-agent\.env`) has a valid `GOOGLE_API_KEY`. (Creating a "New Project" in AI Studio is recommended for higher limits).

## 2. Start the AI Backend
The backend handles the AI agents, drug generation, and analysis.

1. Open a terminal.
2. Navigate to the root folder: `d:\my-p3ai-agents\p3ai-agent`
3. Run the following command:
   ```powershell
   python apps\meddrug-agent\backend\meddrug_agent.py
   ```
4. **Success**: You should see "Uvicorn running on http://0.0.0.0:8001".

## 3. Start the Web Frontend
The frontend is the interface you use in the browser.

1. Open a **second** terminal.
2. Navigate to the frontend folder:
   ```powershell
   cd apps\meddrug-agent\frontend
   ```
3. Run the development server:
   ```powershell
   npm run dev
   ```
4. **Success**: You should see a link like `http://localhost:3000/`.

## 4. Access the App
Open your browser and go to: **http://localhost:3000** (or whatever port is shown in the terminal)

---

### Shortcuts (PowerShell)
To restart everything quickly, you can run:
```powershell
# Kill existing processes
Get-Process -Name "python", "node" -ErrorAction SilentlyContinue | Stop-Process -Force

# Start Backend
Start-Process powershell -ArgumentList "python apps\meddrug-agent\backend\meddrug_agent.py"

# Start Frontend
Set-Location apps\meddrug-agent\frontend
npm run dev
```
