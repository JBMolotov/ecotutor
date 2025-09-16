# EcoTutor 🌱

EcoTutor é uma plataforma de tutoria personalizada para hábitos sustentáveis que combina planos personalizados, quizzes e trilhas de aprendizado com suporte prático para ações sustentáveis.

## Visão Geral

O EcoTutor utiliza tecnologias de RAG (Retrieval-Augmented Generation) para fornecer respostas contextualizadas e baseadas em fontes confiáveis sobre sustentabilidade. A plataforma também conta com agentes autônomos para orquestrar tarefas como diagnóstico, planejamento, acompanhamento e ajuste de práticas sustentáveis.

## Stack Tecnológica

- **Python + FastAPI + Pydantic**: API simples, contratos tipados e fácil de manter
- **LlamaIndex**: Orquestra o RAG (retriever → prompt → resposta com fontes)
- **LLM via Mistral AI**: Mantém custo e complexidade baixos
- **Embeddings e Vector Store**: HuggingFaceEmbeddings (sentence-transformers/all-MiniLM-L6-v2) + ChromaDB local
- **Armazenamento de documentos**: Pasta local (/data/corpus) com JSON/Markdown/Texto

## Funcionalidades Principais

- **Serviço RAG**: Endpoint `/chat` recebe pergunta → recupera contextos → monta prompt → LLM responde + retorna citações
- **Planos Personalizados**: Criação de planos de hábitos sustentáveis adaptados ao perfil do usuário
- **Quizzes Interativos**: Geração de quizzes sobre tópicos de sustentabilidade
- **Agentes Autônomos**: Orquestração de tarefas complexas utilizando agentes inteligentes

## Estrutura do Projeto

```
ecotutor/
├── config/             # Configurações do projeto
│   └── settings.py     # Configurações centralizadas
├── data/               # Dados da aplicação
│   ├── corpus/         # Documentos de conhecimento
│   └── chroma/         # Base de dados vetorial
├── ecotutor/           # Pacote principal
│   ├── __init__.py
│   ├── api.py          # API FastAPI
│   ├── ingestion.py    # Ingestão de documentos
│   ├── rag.py          # Serviço RAG
│   ├── agents.py       # Agentes autônomos
│   └── schemas.py      # Modelos Pydantic
├── models/             # Definição de modelos
│   └── database.py     # Configuração do banco de dados vetorial
├── indexar.py          # Script para indexação de documentos
├── main.py             # Script principal
├── pyproject.toml      # Configuração do projeto
└── requirements.txt    # Dependências do projeto
```

## Instalação

1. Clone este repositório
2. Instale as dependências:
   ```
   pip install -r requirements.txt
   ```
3. Configure as variáveis de ambiente no arquivo `.env`:
   ```
   MISTRAL_API_KEY=sua_chave_api_mistral
   DEBUG=True
   ```

## Uso

1. **Preparação dos dados**:

   - Adicione documentos (.txt, .pdf, .md, .json) na pasta `data/corpus`
   - Execute o script de indexação:
     ```
     python indexar.py
     ```

2. **Iniciar a API**:

   ```
   python main.py
   ```

   A API estará disponível em `http://localhost:8000`

3. **Endpoints disponíveis**:
   - `/chat` - Chat básico com RAG
   - `/sustainability-advice` - Conselhos sobre sustentabilidade
   - `/habit-plan` - Criação de planos de hábitos
   - `/quiz` - Geração de quizzes
   - `/agent` - Interação com o agente autônomo

## Observabilidade

O EcoTutor utiliza logs estruturados (stdout) e contadores simples para monitorar:

- Quantidade de chamadas
- Latência
- Erros

## Próximos Passos

- Migração do armazenamento de documentos para S3
- Interface de usuário web
- Sistema de feedback para melhorar as respostas
- Integração com APIs externas de dados ambientais
