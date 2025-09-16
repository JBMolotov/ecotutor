"""
Módulo para ingestão de documentos no EcoTutor
"""
import logging
from pathlib import Path
import pdfplumber
import markdown

from llama_index.core import Document, StorageContext
from llama_index.core.node_parser import SentenceSplitter

from config.settings import CORPUS_DIR
from models.database import VectorDatabase

# Configuração de logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

class DocumentIngestion:
    def __init__(self):
        self.vector_db = VectorDatabase()
        self.parser = SentenceSplitter(
            chunk_size=512, 
            chunk_overlap=50
        )
        
    def load_document(self, file_path: Path) -> Document:
        """Carrega um documento de diferentes formatos"""
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {file_path}")
            
        content = ""
        file_extension = file_path.suffix.lower()
        
        if file_extension == ".pdf":
            with pdfplumber.open(file_path) as pdf:
                content = "\n".join(page.extract_text() for page in pdf.pages)
        elif file_extension == ".md":
            content = markdown.markdown(file_path.read_text(encoding="utf-8"))
        elif file_extension in [".txt", ".json"]:
            content = file_path.read_text(encoding="utf-8")
        else:
            raise ValueError(f"Formato de arquivo não suportado: {file_extension}")
            
        return Document(text=content, metadata={"source": str(file_path.name)})
    
    def ingest_documents(self, collection_name="ecotutor_documents"):
        """Ingere todos os documentos da pasta corpus para o ChromaDB"""
        logger.info(f"Iniciando ingestão de documentos da pasta: {CORPUS_DIR}")
        
        documents = []
        for file_path in CORPUS_DIR.glob("**/*.*"):
            if file_path.suffix.lower() in [".pdf", ".txt", ".md", ".json"]:
                try:
                    document = self.load_document(file_path)
                    documents.append(document)
                    logger.info(f"Documento carregado: {file_path.name}")
                except Exception as e:
                    logger.error(f"Erro ao carregar documento {file_path}: {e}")
        
        if not documents:
            logger.warning("Nenhum documento encontrado para ingestão")
            return False
            
        # Obter o índice vetorial e a coleção
        vector_store = self.vector_db.get_or_create_collection(collection_name)
        storage_context = StorageContext.from_defaults(vector_store=vector_store)
        
        # Processar os documentos em chunks e indexar
        nodes = self.parser.get_nodes_from_documents(documents)
        logger.info(f"Criados {len(nodes)} chunks de texto a partir dos documentos")
        
        # Criar índice com os documentos processados
        index = self.vector_db.get_index(collection_name)
        index.insert_nodes(nodes)
        
        logger.info(f"Indexação concluída. {len(nodes)} chunks indexados com sucesso")
        return True


if __name__ == "__main__":
    ingestion = DocumentIngestion()
    ingestion.ingest_documents()
