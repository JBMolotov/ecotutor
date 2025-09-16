"""
Módulo de agentes autônomos do EcoTutor
"""
import logging
from typing import Dict, List, Any, Optional

from llama_index.core import SimpleDirectoryReader
from llama_index.agent import OpenAIAgent
from llama_index.tools import FunctionTool
from llama_index.llms import MistralAI

from config.settings import MISTRAL_API_KEY, MISTRAL_MODEL
from ecotutor.rag import RAGService

# Configuração de logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

class EcoAgent:
    """Agente autônomo para orquestração de tarefas no EcoTutor"""
    
    def __init__(self):
        self.rag_service = RAGService()
        self.llm = MistralAI(
            api_key=MISTRAL_API_KEY,
            model=MISTRAL_MODEL
        )
        
        # Criar ferramentas para o agente
        self.tools = self._create_tools()
        
        # Inicializar o agente
        self.agent = OpenAIAgent.from_tools(
            self.tools,
            llm=self.llm,
            verbose=True
        )
        
    def _create_tools(self) -> List[FunctionTool]:
        """Cria ferramentas para o agente utilizar"""
        
        # Ferramenta para gerar conselhos sobre sustentabilidade
        def get_sustainability_advice(topic: str) -> str:
            """
            Gera conselhos de sustentabilidade sobre um tópico específico
            
            Args:
                topic: Tópico para o qual se deseja conselhos de sustentabilidade
                
            Returns:
                Conselhos formatados sobre o tópico
            """
            result = self.rag_service.get_sustainability_advice(topic)
            return result["response"]
        
        sustainability_tool = FunctionTool.from_defaults(
            fn=get_sustainability_advice,
            name="get_sustainability_advice",
            description="Fornece conselhos específicos sobre práticas sustentáveis para um tópico"
        )
        
        # Ferramenta para criar quizzes de sustentabilidade
        def create_sustainability_quiz(topic: str, difficulty: str = "médio", num_questions: int = 5) -> Dict[str, Any]:
            """
            Cria um quiz sobre sustentabilidade
            
            Args:
                topic: Tópico do quiz
                difficulty: Nível de dificuldade (fácil, médio, difícil)
                num_questions: Número de questões (1-10)
                
            Returns:
                Quiz com perguntas e respostas
            """
            prompt = f"""
            Crie um quiz sobre {topic} com {num_questions} perguntas de dificuldade {difficulty}.
            Para cada pergunta, forneça:
            1. A pergunta
            2. 4 opções de resposta
            3. O índice da resposta correta (0-3)
            4. Uma breve explicação sobre a resposta correta
            
            Formate a resposta como um objeto JSON válido seguindo este formato:
            {{
                "questions": [
                    {{
                        "question": "Pergunta aqui?",
                        "options": ["Opção 1", "Opção 2", "Opção 3", "Opção 4"],
                        "correct_answer": 0,
                        "explanation": "Explicação da resposta correta"
                    }}
                ]
            }}
            """
            
            result = self.rag_service.generate_response(prompt)
            return result["response"]
        
        quiz_tool = FunctionTool.from_defaults(
            fn=create_sustainability_quiz,
            name="create_sustainability_quiz",
            description="Cria um quiz sobre um tópico de sustentabilidade com dificuldade personalizada"
        )
        
        # Ferramenta para criar plano de hábitos sustentáveis
        def create_habit_plan(profile: str, main_interest: str, challenges: str) -> str:
            """
            Cria um plano personalizado de hábitos sustentáveis
            
            Args:
                profile: Descrição do perfil do usuário
                main_interest: Principal interesse em sustentabilidade
                challenges: Desafios para adoção de práticas sustentáveis
                
            Returns:
                Plano personalizado de hábitos sustentáveis
            """
            user_info = {
                "profile": profile,
                "main_interest": main_interest,
                "challenges": challenges
            }
            
            result = self.rag_service.create_eco_habit_plan(user_info)
            return result["response"]
        
        habit_tool = FunctionTool.from_defaults(
            fn=create_habit_plan,
            name="create_habit_plan",
            description="Cria um plano personalizado de hábitos sustentáveis com base no perfil do usuário"
        )
        
        return [sustainability_tool, quiz_tool, habit_tool]
    
    def process_request(self, query: str) -> Dict[str, Any]:
        """
        Processa uma solicitação do usuário utilizando o agente
        
        Args:
            query: Pergunta ou solicitação do usuário
            
        Returns:
            Resposta do agente com possíveis fontes
        """
        logger.info(f"Processando solicitação: {query}")
        
        try:
            response = self.agent.chat(query)
            result = {
                "response": str(response),
                "sources": []  # O agente não retorna fontes diretamente
            }
            
            logger.info("Resposta gerada com sucesso pelo agente")
            return result
            
        except Exception as e:
            logger.error(f"Erro ao processar solicitação: {e}")
            return {
                "response": "Ocorreu um erro ao processar sua solicitação.",
                "sources": []
            }
