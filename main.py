"""
Script principal para execução da API EcoTutor (versão simplificada)
"""
import uvicorn
from pathlib import Path
import logging
import os
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

# Configuração de variáveis
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8000))
DEBUG = os.getenv("DEBUG", "False").lower() == "true"

# Configuração de logging
logging.basicConfig(
    level=logging.DEBUG if DEBUG else logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Diretórios
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
CORPUS_DIR = DATA_DIR / "corpus"
CHROMA_DIR = DATA_DIR / "chroma"

def create_data_directories():
    """Cria os diretórios necessários para o funcionamento da aplicação"""
    DATA_DIR.mkdir(exist_ok=True)
    CORPUS_DIR.mkdir(exist_ok=True)
    CHROMA_DIR.mkdir(exist_ok=True)
    
    logger.info(f"Diretórios de dados criados em: {DATA_DIR}")

def main():
    """Função principal para iniciar o servidor FastAPI"""
    logger.info("Iniciando EcoTutor...")
    
    # Cria diretórios necessários
    create_data_directories()
    
    # Inicia o servidor uvicorn
    logger.info(f"Iniciando API no endereço {API_HOST}:{API_PORT}")
    try:
        uvicorn.run(
            "ecotutor.api:app",
            host=API_HOST,
            port=API_PORT,
            reload=DEBUG
        )
    except ModuleNotFoundError:
        logger.error("ERRO: Módulo não encontrado. Verifique as importações em ecotutor/api.py")
        logger.info("Tente primeiro executar o script test_rag.py para verificar se o sistema RAG funciona corretamente")
        logger.info("    python3 test_rag.py")
        
        # Sugestão para criar uma API mínima
        logger.info("\nPara uma API mínima, você pode criar um arquivo api_minimal.py:")
        logger.info("""
from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "EcoTutor API mínima funcionando!"}

@app.get("/status")
def status():
    return {"status": "ok", "version": "0.1.0"}
""")
        logger.info("\nE executar: python3 -m uvicorn api_minimal:app --host 0.0.0.0 --port 8000")

if __name__ == "__main__":
    main()
