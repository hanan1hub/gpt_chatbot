import os
import requests
from typing import Dict, Optional, AsyncGenerator
import asyncio

class FreeAIService:
    def __init__(self):
        self.groq_api_key = os.getenv("GROQ_API_KEY")
        self.hf_token = os.getenv("HF_API_TOKEN")
        self.ollama_url = "http://localhost:11434"
        
    def check_groq_health(self) -> str:
        """Check if Groq API is available"""
        if not self.groq_api_key:
            return "❌ No API key"
        return "✅ Available"
    
    def check_ollama_health(self) -> str:
        """Check if Ollama is running locally"""
        try:
            response = requests.get(f"{self.ollama_url}/api/tags", timeout=5)
            return "✅ Running" if response.status_code == 200 else "❌ Not running"
        except:
            return "❌ Not installed"
    
    def check_hf_health(self) -> str:
        """Check Hugging Face availability"""
        if not self.hf_token:
            return "❌ No API token"
        return "✅ Available"
    
    def groq_chat(self, message: str) -> Optional[str]:
        """Free Groq API call"""
        if not self.groq_api_key:
            return None
            
        try:
            from groq import Groq
            client = Groq(api_key=self.groq_api_key)
            
            response = client.chat.completions.create(
                messages=[{"role": "user", "content": message}],
                model="llama3-8b-8192",
                temperature=0.7,
                max_tokens=1024
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"Groq error: {e}")
            return None
    
    def ollama_chat(self, message: str) -> Optional[str]:
        """Free local Ollama call"""
        try:
            response = requests.post(
                f"{self.ollama_url}/api/generate",
                json={
                    "model": "gemma3:4b",
                    "prompt": message,
                    "stream": False
                },
                timeout=30
            )
            if response.status_code == 200:
                return response.json()["response"]
            return None
        except Exception as e:
            print(f"Ollama error: {e}")
            return None
    
    def huggingface_chat(self, message: str) -> Optional[str]:
        """Free Hugging Face API call"""
        if not self.hf_token:
            return None
            
        try:
            API_URL = "https://api-inference.huggingface.co/models/microsoft/DialoGPT-large"
            headers = {"Authorization": f"Bearer {self.hf_token}"}
            
            response = requests.post(API_URL, headers=headers, json={
                "inputs": message,
                "parameters": {"max_length": 200}
            }, timeout=30)
            
            if response.status_code == 200:
                result = response.json()
                if isinstance(result, list) and len(result) > 0:
                    return result[0].get("generated_text", "No response")
            return None
        except Exception as e:
            print(f"HuggingFace error: {e}")
            return None
    
    def get_response(self, message: str) -> Dict:
        """Smart free AI routing"""
        # Try Groq first (fastest and free)
        response = self.groq_chat(message)
        if response:
            return {
                "response": response,
                "model": "llama3-8b",
                "provider": "groq"
            }
        
        # Try Ollama second (local and free)
        response = self.ollama_chat(message)
        if response and "error" not in response.lower():
            return {
                "response": response,
                "model": "llama2",
                "provider": "ollama"
            }
        
        # Try Hugging Face
        response = self.huggingface_chat(message)
        if response:
            return {
                "response": response,
                "model": "dialoGPT",
                "provider": "huggingface"
            }
        
        # All AI services failed
        from .rule_bot import RuleBasedBot
        rule_bot = RuleBasedBot()
        return {
            "response": "⚠️ AI services are currently unavailable. " + rule_bot.get_response(message),
            "model": "rule-based",
            "provider": "fallback"
        }
    
    async def get_streaming_response(self, message: str) -> AsyncGenerator[str, None]:
        """Streaming response for AI"""
        # For now, simulate streaming with the regular response
        response_data = self.get_response(message)
        words = response_data["response"].split()
        
        for word in words:
            yield word + " "
            await asyncio.sleep(0.05)