"""
API mínima do EcoTutor para teste
"""
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="EcoTutor API Mínima",
    description="Versão mínima da API do EcoTutor para teste",
    version="0.1.0"
)

class ChatRequest(BaseModel):
    """Modelo para requisição de chat"""
    query: str

class ChatResponse(BaseModel):
    """Modelo para resposta do chat"""
    response: str

@app.get("/")
def read_root():
    return {"message": "EcoTutor API mínima funcionando!"}

@app.get("/status")
def status():
    return {
        "status": "ok", 
        "version": "0.1.0",
        "components": {
            "api": "online",
            "database": "offline",
            "rag": "offline",
            "agents": "offline"
        }
    }

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """Endpoint mínimo de chat"""
    return ChatResponse(
        response=f"Você perguntou: {request.query}. Esta é uma resposta de demonstração da API mínima."
    )
