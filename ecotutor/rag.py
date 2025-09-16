"""
Módulo RAG (Retrieval-Augmented Generation) do EcoTutor
"""
import logging
from typing import Dict, List, Any

from llama_index.core import VectorStoreIndex, Settings
from llama_index.llms.mistralai import MistralAI

from config.settings import MISTRAL_API_KEY, MISTRAL_MODEL
from models.database import VectorDatabase

# Configuração de logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

class RAGService:
    def __init__(self):
        self.vector_db = VectorDatabase()
        self.llm = MistralAI(
            api_key=MISTRAL_API_KEY,
            model=MISTRAL_MODEL
        )
        Settings.llm = self.llm
        self.index = self.vector_db.get_index()
        
    def generate_response(self, query: str, collection_name: str = "ecotutor_documents") -> Dict[str, Any]:
        """Gera uma resposta usando RAG para a pergunta do usuário"""
        logger.info(f"Processando query: {query}")
        
        try:
            # Cria um query engine simples
            query_engine = self.index.as_query_engine(
                similarity_top_k=3
            )
            
            # Gera a resposta
            response = query_engine.query(query)
            
            # Extrai as fontes usadas
            sources = []
            if hasattr(response, "source_nodes"):
                source_nodes = response.source_nodes
                for node in source_nodes:
                    source = {
                        "text": node.get_text(),
                        "metadata": node.metadata,
                        "score": node.score if hasattr(node, "score") else None
                    }
                    sources.append(source)
            
            # Formata a resposta final
            result = {
                "response": str(response),
                "sources": sources
            }
            
            logger.info(f"Resposta gerada com sucesso. Utilizadas {len(sources)} fontes.")
            return result
            
        except Exception as e:
            logger.error(f"Erro ao gerar resposta: {e}")
            return {"response": "Ocorreu um erro ao processar sua pergunta.", "sources": []}
            
    def get_sustainability_advice(self, topic: str) -> Dict[str, Any]:
        """Gera conselhos de sustentabilidade para um tópico específico"""
        prompt = f"""Como especialista em sustentabilidade, forneça conselhos práticos e relevantes sobre:
        
        Tópico: {topic}
        
        Por favor, inclua:
        1. Explicação do impacto ambiental
        2. Ações práticas que uma pessoa comum pode tomar
        3. Benefícios ambientais e pessoais dessas ações
        """
        
        return self.generate_response(prompt)
        
    def create_eco_habit_plan(self, user_info: Dict[str, Any]) -> Dict[str, Any]:
        """Cria um plano personalizado de hábitos sustentáveis"""
        prompt = f"""Como consultor de sustentabilidade, elabore um plano personalizado de hábitos sustentáveis para:
        
        Perfil: {user_info.get('profile', 'Pessoa interessada em sustentabilidade')}
        Interesse principal: {user_info.get('main_interest', 'Redução de impacto ambiental')}
        Desafios: {user_info.get('challenges', 'Tempo limitado e rotina agitada')}
        
        Elabore um plano de 2 semanas com:
        1. 3-5 hábitos sustentáveis realistas para adoção gradual
        2. Como implementar cada hábito no dia-a-dia
        3. Como medir o progresso e impacto ambiental positivo
        """
        
        return self.generate_response(prompt)
