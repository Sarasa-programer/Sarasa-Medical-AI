# SARASA Medical AI - System Architecture

## Overview
SARASA is a multi-agent, retrieval-augmented generation (RAG) platform designed specifically for clinical decision support.

## Components

### 1. API Layer (FastAPI)
- RESTful endpoints for clinical queries
- Request/response validation via Pydantic
- CORS middleware for cross-origin requests

### 2. RAG Engine
- Multi-agent orchestration
- Document retrieval via semantic search
- Local LLM inference (Ollama/vLLM)

### 3. LLM Interface
- Local model support (no external API calls)
- Temperature control for clinical accuracy
- Streaming response support

### 4. Models & Embeddings
- Transformer-based embeddings
- Clinical-domain embeddings (when trained)
- Multi-hop reasoning agents

## Data Flow
1. User submits clinical query via API
2. Query is embedded and compared against document store
3. Top-k documents are retrieved
4. Local LLM generates bounded answer using documents
5. Response returned to user with citations

## Privacy & Compliance
- All processing happens locally
- No external API calls (HIPAA-compliant)
- Audit-ready logging
