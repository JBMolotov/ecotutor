"""
API principal do EcoTutor usando FastAPI
"""
import logging
import time
from typing import Dict, Any, Optional

from fastapi import FastAPI, Depends, HTTPException, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from ecotutor.schemas import (
    ChatRequest, 
    ChatResponse, 
    HabitPlanRequest, 
    SustainabilityAdviceRequest,
    QuizRequest,
    QuizResponse
)
from ecotutor.rag import RAGService
from ecotutor.agents import EcoAgent

# Configuração de logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

# Criação da aplicação FastAPI
app = FastAPI(
    title="EcoTutor API",
    description="API para a plataforma EcoTutor de tutoria sustentável",
    version="0.1.0"
)

# Configuração de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Middleware para logs e métricas
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    
    response = await call_next(request)
    
    process_time = time.time() - start_time
    logger.info(
        f"Path: {request.url.path} | "
        f"Method: {request.method} | "
        f"Status: {response.status_code} | "
        f"Time: {process_time:.4f}s"
    )
    
    return response

# Dependência para injeção do serviço RAG
def get_rag_service():
    return RAGService()

# Dependência para injeção do agente autônomo
def get_eco_agent():
    return EcoAgent()

# Rota raiz
@app.get("/")
def read_root():
    return {"message": "Bem-vindo à API do EcoTutor!"}

# Rota para chat básico usando RAG
@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest, rag_service: RAGService = Depends(get_rag_service)):
    try:
        result = rag_service.generate_response(request.query)
        return ChatResponse(
            response=result["response"],
            sources=result["sources"]
        )
    except Exception as e:
        logger.error(f"Erro ao processar chat: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro ao processar a requisição: {str(e)}"
        )

# Rota para criação de plano de hábitos sustentáveis
@app.post("/habit-plan", response_model=ChatResponse)
def create_habit_plan(request: HabitPlanRequest, rag_service: RAGService = Depends(get_rag_service)):
    try:
        result = rag_service.create_eco_habit_plan(request.user_info.dict())
        return ChatResponse(
            response=result["response"],
            sources=result["sources"]
        )
    except Exception as e:
        logger.error(f"Erro ao criar plano de hábitos: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro ao processar a requisição: {str(e)}"
        )

# Rota para conselhos de sustentabilidade
@app.post("/sustainability-advice", response_model=ChatResponse)
def get_sustainability_advice(
    request: SustainabilityAdviceRequest, 
    rag_service: RAGService = Depends(get_rag_service)
):
    try:
        result = rag_service.get_sustainability_advice(request.topic)
        return ChatResponse(
            response=result["response"],
            sources=result["sources"]
        )
    except Exception as e:
        logger.error(f"Erro ao gerar conselhos de sustentabilidade: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro ao processar a requisição: {str(e)}"
        )

# Rota para processar solicitação via agente autônomo
@app.post("/agent", response_model=ChatResponse)
def process_agent_request(request: ChatRequest, agent: EcoAgent = Depends(get_eco_agent)):
    try:
        result = agent.process_request(request.query)
        return ChatResponse(
            response=result["response"],
            sources=result.get("sources", [])
        )
    except Exception as e:
        logger.error(f"Erro ao processar solicitação com agente: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro ao processar a requisição: {str(e)}"
        )

# Rota para geração de quizzes
@app.post("/quiz", response_model=QuizResponse)
def create_quiz(request: QuizRequest, agent: EcoAgent = Depends(get_eco_agent)):
    try:
        quiz_json = agent.agent.run_tool(
            tool_name="create_sustainability_quiz",
            tool_kwargs={
                "topic": request.topic,
                "difficulty": request.difficulty,
                "num_questions": request.num_questions
            }
        )
        
        # Aqui normalmente seria necessário um processamento adicional para 
        # converter a saída do agente em um objeto QuizResponse válido
        # Isso é uma simplificação para este exemplo
        
        return {
            "questions": quiz_json["questions"],
            "topic": request.topic,
            "difficulty": request.difficulty
        }
    except Exception as e:
        logger.error(f"Erro ao gerar quiz: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro ao processar a requisição: {str(e)}"
        )

# Tratamento de exceções
@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    logger.error(f"Erro não tratado: {exc}")
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "Ocorreu um erro interno no servidor."}
    )
