from pathlib import Path
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, StorageContext
from llama_index.core.embeddings import HuggingFaceEmbedding
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.core import Settings
import chromadb

from config.settings import CHROMA_DIR, EMBEDDING_MODEL, CORPUS_DIR

class VectorDatabase:
    def __init__(self):
        self.chroma_client = chromadb.PersistentClient(path=str(CHROMA_DIR))
        self.embedding_model = HuggingFaceEmbedding(model_name=EMBEDDING_MODEL)
        Settings.embed_model = self.embedding_model
        
    def get_or_create_collection(self, collection_name="ecotutor_documents"):
        """Retorna uma coleção existente ou cria uma nova"""
        collection = self.chroma_client.get_or_create_collection(collection_name)
        vector_store = ChromaVectorStore(chroma_collection=collection)
        return vector_store
    
    def get_index(self, collection_name="ecotutor_documents"):
        """Retorna um VectorStoreIndex para a coleção"""
        vector_store = self.get_or_create_collection(collection_name)
        storage_context = StorageContext.from_defaults(vector_store=vector_store)
        
        # Se não houver documentos indexados, cria um índice vazio
        index = VectorStoreIndex.from_vector_store(
            vector_store,
            storage_context=storage_context,
        )
        return index
        
    def load_and_index_documents(self):
        """Carrega e indexa documentos do diretório de corpus"""
        documents = SimpleDirectoryReader(str(CORPUS_DIR)).load_data()
        vector_store = self.get_or_create_collection()
        storage_context = StorageContext.from_defaults(vector_store=vector_store)
        index = VectorStoreIndex.from_documents(
            documents,
            storage_context=storage_context,
        )
        return index