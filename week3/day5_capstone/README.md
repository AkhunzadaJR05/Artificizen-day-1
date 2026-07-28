# Document Q&A Chatbot API

A RAG-powered chatbot built on FastAPI, Groq, sentence-transformers, and Qdrant.
Built by Abdul Ahad as part of the Artificizen Week 3 training, with contributions
from Abdul Hadi on the ingestion pipeline design.

## Stack

- LLM inference: Groq (`llama-3.3-70b-versatile`)
- Embeddings: sentence-transformers (`all-MiniLM-L6-v2`), local, no API key needed
- Vector database: Qdrant, in-memory mode for this build
- API framework: FastAPI

## Setup

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_groq_api_key_here
```

Get a key at https://console.groq.com. Never commit `.env` or hardcode the key —
`main.py` and `rag_core.py` only ever read it from the environment.

Run the server:

```bash
uvicorn app.main:app --reload
```

The API is now live at `http://127.0.0.1:8000`. Interactive docs are at
`http://127.0.0.1:8000/docs`.

## Ingesting a document

```bash
curl -X POST http://127.0.0.1:8000/ingest \
  -F "file=@your_document.txt"
```

PDF files are also supported (`.pdf` extension), parsed with `pymupdf4llm`.

Response:

```json
{"status": "ok", "filename": "your_document.txt", "chunks_ingested": 12}
```

## Querying

```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"session_id": "session-1", "query": "What is Career Bird?"}'
```

Response:

```json
{
  "answer": "...",
  "sources": [
    {"source": "your_document.txt", "chunk_index": 2},
    {"source": "your_document.txt", "chunk_index": 0}
  ]
}
```

Send more queries with the same `session_id` to continue the conversation —
the last 6 turns are kept in memory and passed to Groq on each call. Repeated
identical queries within the same session are served from an in-memory cache
instead of calling Groq again.

## Streaming

```bash
curl -X POST http://127.0.0.1:8000/chat/stream \
  -H "Content-Type: application/json" \
  -d '{"session_id": "session-1", "query": "What is Career Bird?"}'
```

Tokens stream back as plain text as they're generated.

## Running the tests

```bash
pytest tests/ -v
```

By default this runs against the real Groq API and downloads the real
`all-MiniLM-L6-v2` embedding model on first run (needs `GROQ_API_KEY` set and
network access). This is the intended way to run the suite.

If you're in an environment with no network access to `api.groq.com` or
`huggingface.co`, set:

```bash
OFFLINE_TEST_MODE=1 pytest tests/ -v
```

This replaces the embedding model with random vectors and the Groq client
with a fixed-output fake, so the suite checks request wiring, caching, and
routing, but not real answer quality. Prefer running without this flag
whenever real services are reachable.

## Known limitations

- Qdrant runs in-memory, so ingested documents are lost on server restart.
  Switching to a persisted or cloud Qdrant instance only requires changing
  the client initialization in `rag_core.py`.
- Chat history and the query cache are both plain in-memory dicts keyed by
  `session_id` — fine for a single-process dev server, not for multiple
  workers or a restart-safe deployment.
- The cache does not expire, so a session that asks many distinct questions
  will grow the cache indefinitely for the life of the process.
