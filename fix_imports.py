"""
Script para corrigir problemas de importação do LlamaIndex
"""
import os
import sys
import importlib
from pathlib import Path

def print_colored(text, color="green"):
    colors = {
        "red": "\033[91m",
        "green": "\033[92m",
        "yellow": "\033[93m",
        "blue": "\033[94m",
        "reset": "\033[0m"
    }
    print(f"{colors.get(color, colors['reset'])}{text}{colors['reset']}")

def check_dependency(package_name):
    try:
        importlib.import_module(package_name)
        print_colored(f"✅ {package_name} está instalado corretamente", "green")
        return True
    except ImportError:
        print_colored(f"❌ {package_name} não está instalado", "red")
        return False

def install_dependencies():
    print_colored("Instalando dependências...", "blue")
    os.system("pip install -r requirements.txt")

def main():
    print_colored("Script de correção do EcoTutor", "blue")
    print_colored("Verificando dependências...", "blue")
    
    dependencies = [
        "fastapi",
        "uvicorn",
        "pydantic",
        "python-dotenv",
        "llama_index",
        "chromadb",
        "sentence_transformers",
        "pdfplumber",
        "markdown",
        "mistralai"
    ]
    
    missing = False
    for dep in dependencies:
        if not check_dependency(dep):
            missing = True
    
    if missing:
        print_colored("Algumas dependências estão faltando. Vamos instalá-las...", "yellow")
        install_dependencies()
    else:
        print_colored("Todas as dependências básicas estão instaladas!", "green")
    
    # Verificar importações específicas do LlamaIndex
    llama_index_modules = [
        "llama_index.core",
        "llama_index.llms",
        "llama_index.embeddings",
        "llama_index.vector_stores"
    ]
    
    missing_modules = False
    for module in llama_index_modules:
        if not check_dependency(module):
            missing_modules = True
    
    if missing_modules:
        print_colored("Alguns módulos do LlamaIndex estão faltando. Tentando instalar...", "yellow")
        os.system("pip install llama-index-agent-openai llama-index-llms-mistralai llama-index-embeddings-huggingface llama-index-vector-stores-chroma llama-index-readers-file")
    
    print_colored("\nSetup concluído! Tente executar a aplicação agora.", "green")
    print_colored("Se ainda houver problemas, verifique a documentação do LlamaIndex para a versão atual.", "yellow")

if __name__ == "__main__":
    main()
