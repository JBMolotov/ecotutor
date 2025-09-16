"""
Script de configuração para o EcoTutor
"""
from setuptools import setup, find_packages

setup(
    name="ecotutor",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "fastapi>=0.100.0",
        "uvicorn>=0.22.0",
        "pydantic>=2.0.0",
        "python-dotenv>=1.0.0",
        "llama-index==0.14.2",
        "chromadb>=0.4.0",
        "sentence-transformers>=2.2.2",
        "pdfplumber>=0.10.0",
        "markdown>=3.4.3",
        "mistralai>=0.0.7",
        "python-multipart>=0.0.6",
        "llama-index-agent-openai>=0.1.1",
        "llama-index-llms-mistralai>=0.1.1",
        "llama-index-embeddings-huggingface>=0.1.3",
        "llama-index-vector-stores-chroma>=0.1.2",
        "llama-index-readers-file>=0.1.1",
    ],
    python_requires=">=3.9",
    description="Plataforma de tutoria para hábitos sustentáveis com RAG e agentes autônomos",
    author="EcoTutor Team",
)
