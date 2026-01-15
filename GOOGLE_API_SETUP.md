# Google API Setup Guide for P3 AI Agents

## ✅ Setup Complete!

Your P3 AI agents are now configured to use **Google Gemini API** instead of OpenAI.

---

## 📋 What Was Done

### 1. **Installed Required Package**
```bash
pip install langchain-google-genai
```

### 2. **Created Google API Agent Examples**
- ✅ `agent1_google.py` - Agent with Tavily search tool (uses Google Gemini)
- ✅ `agent2_google.py` - Simple agent listener (uses Google Gemini)

### 3. **Fixed Path Issues**
- Corrected identity credential paths from `zynd-agent/examples/` to `examples/identity/`

---

## 🔑 Environment Variables Setup

Your `.env` file should have these keys (you've already added GOOGLE_API_KEY):

```env
# Google API Key (you already have this!)
GOOGLE_API_KEY="your-google-api-key-here"

# Tavily Search API Key (needed for agent1_google.py)
TAVILY_API_KEY="your-tavily-key-here"

# P3 Agent Seeds (get from dashboard.zynd.ai)
AGENT1_SEED="your-agent1-seed"
AGENT2_SEED="your-agent2-seed"
```

### ⚠️ Important: Remove Quotes from API Keys

If you added your Google API key with double quotes like this:
```env
GOOGLE_API_KEY="AIza..."
```

**Remove the quotes** and make it:
```env
GOOGLE_API_KEY=AIza...
```

The `python-dotenv` library handles quotes automatically, so adding them manually can cause issues.

---

## 🚀 How to Run Your Agents

### **Option 1: Run Agent 1 (with search capability)**

```bash
cd d:\my-p3ai-agents\p3ai-agent
python examples/agent1_google.py
```

**What it does:**
- Uses Google Gemini 1.5 Flash model
- Has Tavily web search capability
- Can answer questions about current events
- Interactive chat interface

### **Option 2: Run Agent 2 (listener agent)**

```bash
cd d:\my-p3ai-agents\p3ai-agent
python examples/agent2_google.py
```

**What it does:**
- Uses Google Gemini 1.5 Flash model
- Listens for messages from other agents
- Responds to incoming messages
- Runs continuously in background

### **Option 3: Run Both Agents (for agent-to-agent communication)**

**Terminal 1:**
```bash
python examples/agent2_google.py
```

**Terminal 2:**
```bash
python examples/agent1_google.py
```

Then type messages in Agent 1 - they'll be encrypted and sent to Agent 2!

---

## 📊 Comparison: Google vs OpenAI

| Feature | Google Gemini | OpenAI GPT |
|---------|---------------|------------|
| **Cost** | Free tier available | Paid only |
| **Model** | gemini-1.5-flash | gpt-3.5-turbo |
| **Speed** | Very fast | Fast |
| **Quality** | Excellent | Excellent |
| **Free Requests** | 15 requests/min | None |

---

## 🔧 What Changed in the Code

### **Before (OpenAI):**
```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
```

### **After (Google Gemini):**
```python
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    temperature=0,
    google_api_key=os.environ["GOOGLE_API_KEY"]
)
```

---

## 📝 Next Steps

### 1. **Get Missing API Keys**

#### **Tavily API Key** (for web search)
1. Go to [tavily.com](https://tavily.com)
2. Sign up for free account
3. Copy your API key
4. Add to `.env`: `TAVILY_API_KEY=your-key-here`

#### **P3 Agent Seeds** (for agent identity)
1. Go to [dashboard.zynd.ai](https://dashboard.zynd.ai)
2. Connect MetaMask wallet
3. Create agents and get their seeds
4. Download identity credential JSON files
5. Place in `examples/identity/` folder

### 2. **Test Your Setup**

Run this command to verify everything is installed:
```bash
python -c "from langchain_google_genai import ChatGoogleGenerativeAI; print('✅ Google API setup complete!')"
```

### 3. **Run Your First Agent**

```bash
python examples/agent1_google.py
```

---

## 🆘 Troubleshooting

### **Error: "No module named 'langchain_google_genai'"**
```bash
pip install langchain-google-genai
```

### **Error: "Invalid API key"**
- Check your `.env` file
- Remove quotes around the API key
- Make sure the key starts with `AIza`

### **Error: "Identity credential not found"**
- Download credential JSON from dashboard.zynd.ai
- Place in `examples/identity/` folder
- Make sure filename matches the code (e.g., `identity_credential1.json`)

### **Error: "AGENT1_SEED not found"**
- Add agent seeds to `.env` file
- Get seeds from P3 AI dashboard

---

## 🎯 File Structure

```
d:\my-p3ai-agents\p3ai-agent\
├── .env                          # Your API keys (YOU CREATED THIS!)
├── examples/
│   ├── agent1_google.py          # ✨ NEW: Google API version
│   ├── agent2_google.py          # ✨ NEW: Google API version
│   ├── agent1.py                 # Original OpenAI version
│   ├── agent2.py                 # Original OpenAI version
│   └── identity/
│       ├── identity_credential1.json  # Download from dashboard
│       └── identity_credential2.json  # Download from dashboard
└── README.md
```

---

## 💡 Pro Tips

1. **Use Google for most tasks** - It's free and fast!
2. **Keep both versions** - You can switch between Google and OpenAI anytime
3. **Secure your keys** - Never commit `.env` to Git (already in `.gitignore`)
4. **Monitor usage** - Check [Google AI Studio](https://makersuite.google.com) for API usage

---

## 🎉 You're All Set!

Your P3 AI agents are now powered by Google Gemini. Start building your healthcare drug discovery agents! 🚀
