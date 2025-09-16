"""
Script de verificação do ambiente EcoTutor
"""
import sys
import importlib
from pathlib import Path

def check_import(module_name):
    try:
        module = importlib.import_module(module_name)
        print(f"✅ {module_name} importado com sucesso")
        return True
    except ImportError as e:
        print(f"❌ Erro ao importar {module_name}: {e}")
        return False

def check_directory(directory_path):
    path = Path(directory_path)
    if path.exists():
        print(f"✅ Diretório {directory_path} existe")
        return True
    else:
        print(f"❌ Diretório {directory_path} não existe")
        return False

def main():
    print("\n=== Verificação do Ambiente EcoTutor ===\n")
    
    # Verificar Python
    python_version = sys.version.split()[0]
    print(f"Versão do Python: {python_version}")
    
    # Verificar imports básicos
    basic_modules = ["fastapi", "uvicorn", "pydantic", "dotenv"]
    for module in basic_modules:
        check_import(module)
    
    # Verificar imports do LlamaIndex
    llama_modules = [
        "llama_index",
        "llama_index.core",
        "llama_index.core.embeddings",
    ]
    for module in llama_modules:
        check_import(module)
    
    # Verificar imports específicos do LlamaIndex
    specific_modules = [
        "llama_index.vector_stores.chroma",
        "llama_index.llms.mistralai"
    ]
    for module in specific_modules:
        check_import(module)
    
    # Verificar diretórios
    print("\n=== Verificação de Diretórios ===\n")
    dirs = [
        "data",
        "data/corpus",
        "data/chroma",
        "config",
        "models",
        "ecotutor"
    ]
    for directory in dirs:
        check_directory(directory)
    
    print("\n=== Resultado ===\n")
    
    # Verificar se há arquivos no corpus
    corpus_dir = Path("data/corpus")
    if corpus_dir.exists():
        files = list(corpus_dir.glob("*.*"))
        if files:
            print(f"✅ {len(files)} arquivo(s) encontrado(s) no diretório corpus:")
            for f in files:
                print(f"  - {f.name}")
        else:
            print("❌ Nenhum arquivo encontrado no diretório corpus")
    
    print("\nPara corrigir problemas, consulte o arquivo TROUBLESHOOTING.md")

if __name__ == "__main__":
    main()
