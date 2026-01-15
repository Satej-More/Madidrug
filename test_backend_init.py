import os
from dotenv import load_dotenv
from madidrug_agent.agent import AgentConfig, ZyndAIAgent
from langchain_google_genai import ChatGoogleGenerativeAI

# Robust Dotenv Loading
env_path = os.path.abspath(os.path.join(os.path.dirname(__file__), ".env"))
print(f"Loading .env from: {env_path}")
load_dotenv(env_path)

# Test LLM
try:
    print("Testing LLM initialization...")
    google_api_key = os.environ.get("GOOGLE_API_KEY", "")
    print(f"Key starts with: {google_api_key[:8]}")
    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",
        temperature=0.1,
        google_api_key=google_api_key
    )
    print("LLM Initialized.")
except Exception as e:
    print(f"LLM Error: {e}")

# Test Agent
try:
    print("Testing ZyndAIAgent initialization...")
    AGENT_SEED = os.environ.get("AGENT1_SEED")
    agent_config = AgentConfig(
        registry_url="https://registry.zynd.ai",
        mqtt_broker_url="mqtt://registry.zynd.ai:1883",
        identity_credential_path=os.path.abspath(os.path.join(os.path.dirname(__file__), "examples", "identity", "identity_credential1.json")),
        secret_seed=AGENT_SEED
    )
    p3_agent = ZyndAIAgent(agent_config=agent_config)
    print("ZyndAIAgent Initialized.")
except Exception as e:
    print(f"ZyndAIAgent Error: {e}")
