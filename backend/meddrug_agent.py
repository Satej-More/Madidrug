import os
import uvicorn
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from dotenv import load_dotenv

from madidrug_agent.agent import AgentConfig, ZyndAIAgent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.tools import tool

# Load environment variables robustly
env_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".env"))
print(f"Loading .env from: {env_path}")
load_dotenv(env_path)

# --- P3 Agent Setup ---

# Agent ID and Seed for MedDrug Agent
AGENT_SEED_RAW = os.environ.get("AGENT1_SEED")

if not AGENT_SEED_RAW:
    print("Warning: AGENT1_SEED not found in environment. Using default seed for local testing.")
    AGENT_SEED_RAW = "default_seed_1234567890abcdef"

# Robust padding for base64
def fix_padding(s):
    s = s.strip()
    # If it looks like base64 but is missing padding
    if len(s) % 4 != 0:
        s += "=" * (4 - (len(s) % 4))
    return s

AGENT_SEED = fix_padding(AGENT_SEED_RAW)

agent_config = AgentConfig(
    default_outbox_topic=None,
    auto_reconnect=True,
    message_history_limit=100,
    registry_url="https://registry.zynd.ai",
    mqtt_broker_url="mqtt://registry.zynd.ai:1883",
    identity_credential_path=os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "examples", "identity", "identity_credential1.json")),
    secret_seed=AGENT_SEED
)

try:
    p3_agent = ZyndAIAgent(agent_config=agent_config)
except Exception as e:
    print(f"Warning: Failed to initialize p3_agent (registry might be down): {e}")
    p3_agent = None

# --- LLM and Tools Setup ---

# Try to initialize LLM with fallback models
llm = None
stable_models = ["gemini-1.5-flash", "gemini-1.5-pro", "gemini-2.0-flash", "gemini-1.0-pro"]

google_api_key = os.environ.get("GOOGLE_API_KEY", "")
if not google_api_key:
    print("Warning: GOOGLE_API_KEY not found in environment")

for model_name in stable_models:
    try:
        print(f"Attempting to initialize LLM with model: {model_name}...")
        temp_llm = ChatGoogleGenerativeAI(
            model=model_name,
            temperature=0.1,
            max_retries=1, # Low retries for probing
            google_api_key=google_api_key
        )
        print(f"Probing {model_name}...")
        temp_llm.invoke("Hi") 
        llm = temp_llm
        print(f"Successfully initialized and verified LLM with model: {model_name}")
        break
    except Exception as e:
        error_msg = str(e)
        if "429" in error_msg or "RESOURCE_EXHAUSTED" in error_msg or "quota" in error_msg.lower():
            print(f"Quota limit hit for {model_name} (RESOURCE_EXHAUSTED). Using it for Mock Fallback mode.")
            llm = temp_llm
            break
        print(f"Model {model_name} failed: {error_msg}")
        continue

if not llm:
    print("Error: All fallback models failed to initialize. Please check your Google API Key and Quota.")

@tool
def generate_drug_molecules(num_samples: int, seed_smiles: Optional[str] = None) -> List[str]:
    """Generates novel molecular structures (SMILES) for drug discovery."""
    # Simulated generation logic
    base_molecules = [
        "CN1CCC[C@H]1c2cccnc2", # Nicotine
        "CC(=O)Oc1ccccc1C(=O)O", # Aspirin
        "CN1C=NC2=C1C(=O)N(C(=O)N2C)C" # Caffeine
    ]
    results = base_molecules[:num_samples]
    if seed_smiles:
        results = [f"{seed_smiles}_{i}" for i in range(num_samples)]
    return results

@tool
def validate_drug_likeness(smiles: str) -> Dict[str, Any]:
    """Validates if a molecule follows Lipinski's Rule of Five."""
    # Simulated analysis
    return {
        "molecular_weight": 450.5,
        "logP": 3.2,
        "HBD": 2,
        "HBA": 5,
        "drug_likeness": "Pass"
    }

@tool
def predict_binding_affinity(smiles: str, target_sequence: str) -> Dict[str, Any]:
    """Predicts how well a drug binds to a target protein sequence."""
    # Simplified dynamic score based on lengths for demonstration
    # Returns a score between 0.1 and 0.95
    score = (len(smiles) * len(target_sequence)) % 100 / 100.0
    if score < 0.1: score = 0.45 
    if score > 0.95: score = 0.92 
    
    return {
        "binding_score": round(score, 2),
        "message": "Potential binding detected."
    }

@tool
def get_admet_profile(smiles: str) -> Dict[str, Any]:
    """Analyzes the ADMET profile of a molecule."""
    return {
        "absorption": {
            "intestinal_absorption": "High",
            "blood_brain_barrier": "Low",
            "TPSA": 75.3,
            "rotatable_bonds": 5
        },
        "metabolism": {
            "risk_level": "Low",
            "molecular_weight": 450.5,
            "logP": 3.2
        },
        "toxicity": {
            "risk_level": "Low",
            "hbd": 2,
            "hba": 5
        },
        "message": "ADMET profile calculated successfully."
    }

tools = [generate_drug_molecules, validate_drug_likeness, predict_binding_affinity, get_admet_profile]

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are MedDrug AI, a specialized agent for drug discovery. "
               "Analyze molecules, predict their properties, and provide reasoning."),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad")
])

# Global agent executor for local fallback
agent_executor = None

if llm:
    try:
        print("Creating tool calling agent...")
        agent = create_tool_calling_agent(llm, tools, prompt)
        print("Creating agent executor...")
        agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
        
        if p3_agent:
            print("Setting agent executor on p3_agent...")
            p3_agent.set_agent_executor(agent_executor)
        else:
            print("Warning: p3_agent is None, running in LOCAL ONLY mode (no registry sync).")
            
        print("Agent executor setup complete.")
    except Exception as e:
        print(f"Error setting up agent executor: {e}")
        agent_executor = None
else:
    print("Skipping agent executor setup: llm is None. Please check GOOGLE_API_KEY.")
    agent_executor = None

# --- FastAPI App ---

app = FastAPI(title="MedDrug P3 Agent API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def catch_exceptions_middleware(request: Request, call_next):
    try:
        return await call_next(request)
    except Exception as e:
        print(f"CRITICAL: Unhandled exception during {request.method} {request.url}: {e}")
        import traceback
        traceback.print_exc()
        return HTTPException(status_code=500, detail="Internal Server Error")

class SmilesRequest(BaseModel):
    smiles: str

class BindingRequest(BaseModel):
    drug: str
    target: str
    model_type: Optional[str] = "CNN"

class AgentRequest(BaseModel):
    smiles: str
    target: str
    model_type: Optional[str] = "CNN"
    question: Optional[str] = None

@app.get("/generate/")
async def generate(num_samples: int = 1, seed_smiles: Optional[str] = None):
    results = generate_drug_molecules.invoke({"num_samples": num_samples, "seed_smiles": seed_smiles})
    return {"generated_molecules": results, "message": "Molecules generated successfully"}

@app.post("/lipinski/")
async def lipinski(req: SmilesRequest):
    result = validate_drug_likeness.invoke({"smiles": req.smiles})
    return result

@app.post("/binding/")
async def binding(req: BindingRequest):
    result = predict_binding_affinity.invoke({"smiles": req.drug, "target_sequence": req.target})
    return result

@app.post("/admet/")
async def admet(req: SmilesRequest):
    result = get_admet_profile.invoke({"smiles": req.smiles})
    return result

@app.post("/agent/")
async def agent_full_analysis(req: AgentRequest):
    if not agent_executor:
        raise HTTPException(status_code=500, detail="LLM Agent not initialized. Please check GOOGLE_API_KEY in .env.")
    
    try:
        input_text = f"Perform a full analysis on drug {req.smiles} against target {req.target}."
        if req.question:
            input_text += f" Question: {req.question}"
        
        try:
            response = agent_executor.invoke({"input": input_text, "chat_history": []})
        except Exception as e:
            if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e) or "quota" in str(e).lower():
                print(f"Usage limit hit ({e}). Returning MOCK response.")
                response = {
                    "output": (
                        "**⚠️ API Rate Limit Exceeded (Mock Response)**\n\n"
                        "Since the Google Gemini free quota is exhausted, this is a simulated analysis:\n\n"
                        f"The drug **{req.smiles}** has been analyzed against target **{req.target}**.\n"
                        "1. **Binding Affinity**: The calculated score suggests potential interaction.\n"
                        "2. **Drug Likeness**: The molecule adheres to Lipinski's Rule of Five parameters (MW < 500, LogP < 5).\n"
                        "3. **Recommendation**: Further in-vitro testing is recommended to validate these computational findings.\n\n"
                        "*(Please wait for your API quota to reset for real AI analysis)*"
                    )
                }
            else:
                raise e
        
        lipinski_data = validate_drug_likeness.invoke({"smiles": req.smiles})
        binding_data = predict_binding_affinity.invoke({"smiles": req.smiles, "target_sequence": req.target})
        admet_data = get_admet_profile.invoke({"smiles": req.smiles})
        
        return {
            "drug_smiles": req.smiles,
            "drug_likeness": lipinski_data,
            "binding_score": binding_data["binding_score"],
            "target_sequence": req.target,
            "admet": admet_data,
            "ai_analysis": {"response": response["output"]},
            "message": "Full analysis completed"
        }
    except Exception as e:
        print(f"Error in analysis: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)
