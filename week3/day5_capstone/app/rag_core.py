from dotenv import load_dotenv
load_dotenv()
import os
import hashlib
from typing import List, Dict

from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from groq import Groq

COLLECTION = "capstone_docs"
EMBED_DIM = 384

_embed_model = None
_qdrant = None
_groq_client = None

chat_history: Dict[str, List[dict]] = {}
query_cache: Dict[str, dict] = {}


def get_embed_model():
    global _embed_model
    if _embed_model is None:
        _embed_model = SentenceTransformer("all-MiniLM-L6-v2")
    return _embed_model


def get_qdrant():
    global _qdrant
    if _qdrant is None:
        _qdrant = QdrantClient(":memory:")
        _qdrant.create_collection(
            collection_name=COLLECTION,
            vectors_config=VectorParams(size=EMBED_DIM, distance=Distance.COSINE),
        )
    return _qdrant


def get_groq_client():
    global _groq_client
    if _groq_client is None:
        _groq_client = Groq(api_key=os.environ.get("GROQ_API_KEY", ""))
    return _groq_client


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")
    chunks = []
    start = 0
    step = chunk_size - overlap
    while start < len(text):
        chunks.append(text[start:start + chunk_size])
        start += step
    return chunks


def ingest_text(text: str, filename: str) -> int:
    chunks = chunk_text(text)
    embeddings = get_embed_model().encode(chunks)
    existing_count = get_qdrant().count(collection_name=COLLECTION).count

    points = [
        PointStruct(
            id=existing_count + i,
            vector=embeddings[i].tolist(),
            payload={"text": chunks[i], "source": filename, "chunk_index": i},
        )
        for i in range(len(chunks))
    ]
    get_qdrant().upsert(collection_name=COLLECTION, points=points)
    return len(chunks)


def retrieve(query: str, top_k: int = 3) -> List[dict]:
    query_vector = get_embed_model().encode([query])[0].tolist()
    results = get_qdrant().query_points(
        collection_name=COLLECTION, query=query_vector, limit=top_k
    ).points
    return [
        {"text": r.payload["text"], "source": r.payload["source"], "chunk_index": r.payload["chunk_index"]}
        for r in results
    ]


def build_prompt(query: str, chunks: List[dict]) -> str:
    context_block = "\n\n".join(f"[{i + 1}] {c['text']}" for i, c in enumerate(chunks))
    return (
        f"Context:\n{context_block}\n\nQuestion: {query}\n\n"
        f"Answer using only the context above. If the answer is not in the "
        f"context, say: I don't know."
    )


def cache_key_for(session_id: str, query: str) -> str:
    return hashlib.md5(f"{session_id}:{query}".encode()).hexdigest()


def answer_query(session_id: str, query: str, top_k: int = 3) -> dict:
    key = cache_key_for(session_id, query)
    if key in query_cache:
        return {**query_cache[key], "cache_hit": True}

    chunks = retrieve(query, top_k=top_k)
    prompt = build_prompt(query, chunks)

    history = chat_history.get(session_id, [])
    messages = history[-6:] + [{"role": "user", "content": prompt}]

    response = get_groq_client().chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        temperature=0,
    )
    answer = response.choices[0].message.content

    history.append({"role": "user", "content": query})
    history.append({"role": "assistant", "content": answer})
    chat_history[session_id] = history[-6:]

    sources = [{"source": c["source"], "chunk_index": c["chunk_index"]} for c in chunks]
    result = {"answer": answer, "sources": sources}
    query_cache[key] = result
    return {**result, "cache_hit": False}


def stream_answer(query: str, top_k: int = 3):
    chunks = retrieve(query, top_k=top_k)
    prompt = build_prompt(query, chunks)

    stream = get_groq_client().chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
        stream=True,
    )
    for event in stream:
        token = event.choices[0].delta.content
        if token:
            yield token
