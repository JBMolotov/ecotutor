"""
Script simplificado para testar o sistema RAG do EcoTutor
"""
import os
import logging
from pathlib import Path
from dotenv import load_dotenv

from llama_index.core import (
    VectorStoreIndex,
    SimpleDirectoryReader,
    Settings,
    StorageContext
)
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.llms.mistralai import MistralAI
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
import chromadb

# Configuração de logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

# Carregar variáveis de ambiente
load_dotenv()

# Definir diretórios
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
CORPUS_DIR = DATA_DIR / "corpus"
CHROMA_DIR = DATA_DIR / "chroma"

# Criar diretórios se não existirem
DATA_DIR.mkdir(exist_ok=True)
CORPUS_DIR.mkdir(exist_ok=True)
CHROMA_DIR.mkdir(exist_ok=True)

# Configurações
MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY", "")
MISTRAL_MODEL = os.getenv("MISTRAL_MODEL", "mistral-large-latest")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")

def setup_llm():
    """Configura o modelo de linguagem"""
    llm = MistralAI(api_key=MISTRAL_API_KEY, model=MISTRAL_MODEL)
    Settings.llm = llm
    return llm

def setup_embeddings():
    """Configura o modelo de embeddings"""
    embed_model = HuggingFaceEmbedding(
        model_name=EMBEDDING_MODEL,
        device="cpu"  # Força o uso da CPU
    )
    Settings.embed_model = embed_model
    return embed_model

def index_documents():
    """Indexa os documentos do corpus"""
    logger.info("Carregando documentos...")
    
    # Verificar se há documentos no corpus
    doc_files = list(CORPUS_DIR.glob("**/*.*"))
    if not doc_files:
        logger.error(f"Nenhum documento encontrado em {CORPUS_DIR}")
        return None
        
    logger.info(f"Encontrados {len(doc_files)} documentos")
    
    # Carregar documentos
    documents = SimpleDirectoryReader(str(CORPUS_DIR)).load_data()
    logger.info(f"Carregados {len(documents)} documentos")
    
    # Configurar ChromaDB
    chroma_client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    collection = chroma_client.get_or_create_collection("ecotutor_documents")
    vector_store = ChromaVectorStore(chroma_collection=collection)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)
    
    # Indexar documentos
    index = VectorStoreIndex.from_documents(
        documents,
        storage_context=storage_context,
    )
    
    logger.info("Indexação concluída com sucesso")
    return index

def load_index():
    """Carrega um índice existente"""
    chroma_client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    collection = chroma_client.get_or_create_collection("ecotutor_documents")
    vector_store = ChromaVectorStore(chroma_collection=collection)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)
    
    index = VectorStoreIndex.from_vector_store(
        vector_store,
        storage_context=storage_context,
    )
    return index

def ask_question(index, question):
    """Pergunta algo ao sistema RAG"""
    query_engine = index.as_query_engine(similarity_top_k=2)
    response = query_engine.query(question)
    
    print("\n" + "=" * 50)
    print(f"Pergunta: {question}")
    print("-" * 50)
    print(f"Resposta: {response}")
    print("=" * 50 + "\n")
    
    # Mostrar fontes se disponíveis
    if hasattr(response, "source_nodes") and response.source_nodes:
        print("Fontes utilizadas:")
        for i, node in enumerate(response.source_nodes):
            print(f"Fonte {i+1}:")
            print(f"- Conteúdo: {node.get_text()[:150]}...")
            print(f"- Score: {node.score if hasattr(node, 'score') else 'N/A'}")
            print()

def main():
    """Função principal"""
    logger.info("Iniciando sistema RAG simplificado do EcoTutor")
    
    # Configurar LLM e embeddings
    setup_llm()
    setup_embeddings()
    
    # Verificar se já existe um índice
    if CHROMA_DIR.exists() and any(CHROMA_DIR.iterdir()):
        logger.info("Carregando índice existente...")
        index = load_index()
    else:
        logger.info("Criando novo índice...")
        index = index_documents()
    
    if index is None:
        logger.error("Não foi possível carregar ou criar o índice. Saindo.")
        return
    
    # Perguntas para testar o sistema
    questions = [
        "Como posso reduzir meu consumo de energia em casa?",
        "Quais são as melhores práticas para redução de resíduos na cozinha?",
        "Como a redução de resíduos impacta o meio ambiente?",
        "Que ações posso tomar para ter uma casa mais sustentável?"
    ]
    
    for question in questions:
        ask_question(index, question)

if __name__ == "__main__":
    main()
