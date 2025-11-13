from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from models.free_ai_service import FreeAIService
from models.rule_bot import RuleBasedBot
import os
from dotenv import load_dotenv
import uvicorn

# Load environment variables
load_dotenv()

app = FastAPI(title="Free AI Chatbot API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
free_ai = FreeAIService()
rule_bot = RuleBasedBot()

class ChatRequest(BaseModel):
    message: str
    use_ai: bool = True  # Toggle between AI and rule-based
    stream: bool = False

class ModelInfo(BaseModel):
    name: str
    provider: str
    status: str

@app.get("/")
async def root():
    return {"message": "Free AI Chatbot API is running!"}

@app.get("/models")
async def get_available_models():
    models = [
        ModelInfo(name="Rule-Based Bot", provider="Custom", status="✅ Always Available"),
        ModelInfo(name="Groq AI", provider="Groq", status="✅ Free API"),
        ModelInfo(name="Ollama Local", provider="Ollama", status="🔄 Check Local"),
        ModelInfo(name="Hugging Face", provider="HF", status="✅ Free Tier")
    ]
    return models

@app.get("/health")
async def health_check():
    services = {
        "rule_bot": "✅ Available",
        "groq": free_ai.check_groq_health(),
        "ollama": free_ai.check_ollama_health(),
        "huggingface": free_ai.check_hf_health()
    }
    return services

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    try:
        if not request.message.strip():
            raise HTTPException(status_code=400, detail="Message cannot be empty")
        
        if not request.use_ai:
            # Use rule-based bot
            response = rule_bot.get_response(request.message)
            return {
                "response": response,
                "model": "rule-based",
                "provider": "custom"
            }
        else:
            # Use AI services
            response = free_ai.get_response(request.message)
            return {
                "response": response["response"],
                "model": response["model"],
                "provider": response["provider"]
            }
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/chat/stream")
async def chat_stream(request: ChatRequest):
    async def generate():
        try:
            if not request.use_ai:
                # Rule-based streaming simulation
                response = rule_bot.get_response(request.message)
                for word in response.split():
                    yield f"data: {word} \n\n"
                    import asyncio
                    await asyncio.sleep(0.05)
            else:
                # AI streaming
                async for chunk in free_ai.get_streaming_response(request.message):
                    yield f"data: {chunk}\n\n"
            
            yield "data: [DONE]\n\n"
            
        except Exception as e:
            yield f"data: Error: {str(e)}\n\n"
    
    return StreamingResponse(generate(), media_type="text/plain")

# if __name__ == "__main__":
#     uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)y
