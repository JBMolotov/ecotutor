# Instruções para Resolução de Problemas do EcoTutor

Estamos enfrentando problemas com as importações do LlamaIndex. O pacote `llama-index` passou por mudanças significativas, tornando a importação modular. Vamos corrigir esses problemas seguindo os passos abaixo:

## 1. Instalar as dependências corretas

```bash
pip install -e .
```

Este comando instalará o projeto em modo de desenvolvimento, garantindo que todas as dependências listadas no arquivo `setup.py` sejam instaladas corretamente.

## 2. Testar apenas o componente RAG

Criamos um script simplificado para testar apenas o componente RAG do sistema. Execute:

```bash
python test_rag.py
```

Este script:

- Carrega documentos da pasta `/data/corpus`
- Cria um índice vetorial usando ChromaDB
- Configura o LLM Mistral AI
- Faz algumas perguntas de exemplo para testar o sistema

## 3. Se ainda houver problemas de importação

Se ainda houver problemas com as importações, pode ser necessário instalar manualmente os pacotes específicos:

```bash
pip install llama-index==0.14.2 chromadb sentence-transformers mistralai
pip install llama-index-vector-stores-chroma llama-index-llms-mistralai llama-index-embeddings-huggingface
```

## 4. Verificar a documentação do LlamaIndex

A versão mais recente do LlamaIndex utiliza uma estrutura mais modular. Para mais informações, consulte a documentação oficial:

```
https://docs.llamaindex.ai/en/stable/
```

## 5. Reiniciar o projeto passo a passo

Se preferir recomeçar com uma abordagem mais simplificada, siga estes passos:

1. **Ambiente Virtual**: Crie um ambiente virtual Python

   ```bash
   python -m venv venv
   source venv/bin/activate  # No Linux/Mac
   ```

2. **Instalar Dependências Básicas**:

   ```bash
   pip install fastapi uvicorn python-dotenv llama-index chromadb sentence-transformers mistralai
   ```

3. **Executar o Script de Teste**:

   ```bash
   python test_rag.py
   ```

4. **Se o teste for bem-sucedido, iniciar a API**:
   ```bash
   python main.py
   ```

## Estrutura Simplificada

Para solucionar os problemas rapidamente, estamos usando uma abordagem mais simplificada:

- **test_rag.py**: Demonstração simples do sistema RAG
- **setup.py**: Instalação adequada das dependências
- **fix_imports.py**: Verificação e correção de problemas de importação

## Notas Importantes

- A API do LlamaIndex mudou significativamente nas versões recentes
- Os pacotes agora são separados (modularizados)
- É importante usar imports consistentes dentro do projeto

Se você ainda enfrentar problemas após seguir estas instruções, entre em contato comigo para obter suporte adicional.
