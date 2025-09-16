"""
Modelos Pydantic para a API do EcoTutor
"""
from typing import Dict, List, Optional, Any
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """Modelo para requisição de chat"""
    query: str = Field(..., description="Pergunta ou mensagem do usuário")
    user_id: Optional[str] = Field(None, description="ID do usuário (opcional)")


class ChatResponse(BaseModel):
    """Modelo para resposta do chat"""
    response: str = Field(..., description="Resposta gerada pelo sistema")
    sources: List[Dict[str, Any]] = Field(default_factory=list, description="Fontes utilizadas para gerar a resposta")


class UserProfile(BaseModel):
    """Perfil do usuário para personalização"""
    name: Optional[str] = None
    profile: str = Field(..., description="Descrição do perfil do usuário")
    main_interest: str = Field(..., description="Principal interesse em sustentabilidade")
    challenges: str = Field(..., description="Desafios para adoção de práticas sustentáveis")


class HabitPlanRequest(BaseModel):
    """Requisição para criação de plano de hábitos"""
    user_info: UserProfile = Field(..., description="Informações do usuário")


class SustainabilityAdviceRequest(BaseModel):
    """Requisição para conselhos de sustentabilidade"""
    topic: str = Field(..., description="Tópico para o qual se deseja conselhos")


class QuizQuestion(BaseModel):
    """Modelo para perguntas de quiz"""
    question: str
    options: List[str]
    correct_answer: int
    explanation: str


class QuizRequest(BaseModel):
    """Requisição para geração de quiz de sustentabilidade"""
    topic: str = Field(..., description="Tópico para o quiz")
    difficulty: str = Field("médio", description="Nível de dificuldade (fácil, médio, difícil)")
    num_questions: int = Field(5, description="Número de perguntas", ge=1, le=10)


class QuizResponse(BaseModel):
    """Resposta com quiz gerado"""
    questions: List[QuizQuestion]
    topic: str
    difficulty: str
