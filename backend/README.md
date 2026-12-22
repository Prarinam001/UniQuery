## Command

1. uv init
2. uv add -r agentic-rag/requirements.txt


UniQuery/
├── backend/                      # FastAPI + Agentic RAG Python project
│   ├── .venv/                    # Managed by uv
│   ├── src/
│   │   └── uniquery/
│   │       ├── __init__.py
│   │       ├── main.py           # FastAPI app entry point & CORS setup
│   │       ├── config.py         # Pydantic Settings (loads .env)
│   │       ├── api/              # FastAPI route handlers (endpoints)
│   │       │   └── routes.py
│   │       ├── schemas/          # Pydantic request/response models
│   │       │   └── chat.py
│   │       └── agent/            # Your extracted agentic RAG code
│   │           ├── graph.py      # LangGraph workflow / nodes
│   │           ├── tools.py      # Retrieval & custom tools
│   │           └── ingest.py     # Document chunking & embedding pipeline
│   ├── notebooks/                # Move agentic_rag.ipynb here for experiments
│   ├── pyproject.toml            # Single source of truth for Python deps
│   └── uv.lock
│
├── frontend/                     # React + Vite + TypeScript app
│   ├── public/
│   ├── src/
│   │   ├── api/                  # API client (Axios / fetch functions)
│   │   ├── components/           # Reusable UI (ChatBox, SourceCard, etc.)
│   │   ├── features/             # Feature-specific logic & hooks
│   │   ├── types/                # TypeScript interfaces matching backend schemas
│   │   ├── App.tsx
│   │   └── main.tsx
│   ├── index.html
│   ├── package.json
│   └── vite.config.ts
│
├── .env                          # Environment variables (API keys, DB URLs)
├── .gitignore                    # Ignore .venv, node_modules, .env
└── README.md