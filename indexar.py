"""
Script para indexação de documentos no EcoTutor
"""
import argparse
import logging
from pathlib import Path
import shutil

from config.settings import CORPUS_DIR, CHROMA_DIR
from ecotutor.ingestion import DocumentIngestion

# Configuração de logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

def index_documents(reset_index: bool = False):
    """
    Realiza a indexação dos documentos do corpus
    
    Args:
        reset_index: Se True, limpa o índice existente antes de reindexar
    """
    if reset_index and CHROMA_DIR.exists():
        logger.info(f"Removendo índice existente em {CHROMA_DIR}")
        shutil.rmtree(CHROMA_DIR)
        CHROMA_DIR.mkdir(exist_ok=True)
    
    logger.info("Iniciando indexação de documentos")
    ingestion = DocumentIngestion()
    success = ingestion.ingest_documents()
    
    if success:
        logger.info("Indexação concluída com sucesso!")
    else:
        logger.warning("Indexação concluída, mas nenhum documento foi processado.")

def main():
    parser = argparse.ArgumentParser(description="Ferramenta de indexação de documentos do EcoTutor")
    parser.add_argument(
        "--reset", 
        action="store_true", 
        help="Limpar o índice existente antes de reindexar"
    )
    
    args = parser.parse_args()
    
    # Verificar se existem documentos no corpus
    num_docs = len(list(CORPUS_DIR.glob("**/*.*")))
    if num_docs == 0:
        logger.warning(f"Nenhum documento encontrado no diretório {CORPUS_DIR}.")
        logger.info("Adicione documentos (.txt, .pdf, .md, .json) nesse diretório e execute este script novamente.")
        return
        
    logger.info(f"Encontrados {num_docs} arquivos no diretório do corpus.")
    
    # Realizar indexação
    index_documents(reset_index=args.reset)

if __name__ == "__main__":
    main()
