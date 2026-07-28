"""
Day 5: RAG with FastAPI + Multi-Turn Chat + Evaluation
Intern: Abdul Ahad | Artificizen

Run with:
    uvicorn day5_fastapi_rag:app --reload
"""

import os
import hashlib
from typing import List, Dict

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from groq import Groq
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

load_dotenv()

app = FastAPI(title="Week 3 RAG Chatbot")

groq_client = Groq(api_key=os.environ["GROQ_API_KEY"])
embed_model = SentenceTransformer("all-MiniLM-L6-v2")
qdrant = QdrantClient(":memory:")
COLLECTION = "week3_day5_docs"

qdrant.create_collection(
    collection_name=COLLECTION,
    vectors_config=VectorParams(size=384, distance=Distance.COSINE),
)

chat_history: Dict[str, List[dict]] = {}
query_cache: Dict[str, str] = {}


def chunk_text(text, chunk_size=500, overlap=50):
    chunks = []
    start = 0
    step = chunk_size - overlap
    while start < len(text):
        chunks.append(text[start:start + chunk_size])
        start += step
    return chunks


def retrieve(query, top_k=3):
    query_vector = embed_model.encode([query])[0].tolist()
    results = qdrant.query_points(
        collection_name=COLLECTION, query=query_vector, limit=top_k
    ).points
    return [
        {"text": r.payload["text"], "source": r.payload["source"], "chunk_index": r.payload["chunk_index"]}
        for r in results
    ]


def build_prompt(query, chunks):
    context_block = "\n\n".join(f"[{i + 1}] {c['text']}" for i, c in enumerate(chunks))
    return (
        f"Context:\n{context_block}\n\nQuestion: {query}\n\n"
        f"Answer using only the context above. If the answer is not in the "
        f"context, say: I don't know."
    )


# ---------------------------------------------------------------------------
# Request/response models
# ---------------------------------------------------------------------------
class ChatRequest(BaseModel):
    session_id: str
    query: str


class ChatResponse(BaseModel):
    answer: str
    sources: List[dict]


# ---------------------------------------------------------------------------
# Q1 + Capstone: /ingest
# ---------------------------------------------------------------------------
@app.post("/ingest")
async def ingest(file_text: str, filename: str = "uploaded_doc.txt"):
    chunks = chunk_text(file_text)
    embeddings = embed_model.encode(chunks)
    existing_count = qdrant.count(collection_name=COLLECTION).count

    points = [
        PointStruct(
            id=existing_count + i,
            vector=embeddings[i].tolist(),
            payload={"text": chunks[i], "source": filename, "chunk_index": i},
        )
        for i in range(len(chunks))
    ]
    qdrant.upsert(collection_name=COLLECTION, points=points)
    return {"status": "ok", "chunks_ingested": len(chunks)}


# ---------------------------------------------------------------------------
# Q1-Q3: /chat with history and cache
# ---------------------------------------------------------------------------
@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    cache_key = hashlib.md5(f"{request.session_id}:{request.query}".encode()).hexdigest()

    if cache_key in query_cache:
        cached_answer, cached_sources = query_cache[cache_key]
        return ChatResponse(answer=cached_answer, sources=cached_sources)

    chunks = retrieve(request.query)
    prompt = build_prompt(request.query, chunks)

    history = chat_history.get(request.session_id, [])
    messages = history[-6:] + [{"role": "user", "content": prompt}]

    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        temperature=0,
    )
    answer = response.choices[0].message.content

    history.append({"role": "user", "content": request.query})
    history.append({"role": "assistant", "content": answer})
    chat_history[request.session_id] = history[-6:]

    sources = [{"source": c["source"], "chunk_index": c["chunk_index"]} for c in chunks]
    query_cache[cache_key] = (answer, sources)

    return ChatResponse(answer=answer, sources=sources)


# ---------------------------------------------------------------------------
# Q4 + Capstone: /chat/stream
# ---------------------------------------------------------------------------
@app.post("/chat/stream")
async def chat_stream(request: ChatRequest):
    chunks = retrieve(request.query)
    prompt = build_prompt(request.query, chunks)

    def token_generator():
        stream = groq_client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
            stream=True,
        )
        for event in stream:
            token = event.choices[0].delta.content
            if token:
                yield token

    return StreamingResponse(token_generator(), media_type="text/plain")


# ---------------------------------------------------------------------------
# Q5: manual evaluation
# ---------------------------------------------------------------------------
EVAL_SET = [
    {"question": "What is Career Bird?", "expected": "a research and job opportunity aggregation platform"},
    {"question": "What vector database is used?", "expected": "Qdrant"},
    {"question": "Who built the RAG pipeline?", "expected": "Abdul Ahad"},
    {"question": "What LLM provider is used?", "expected": "Groq"},
    {"question": "What embedding model is used?", "expected": "all-MiniLM-L6-v2"},
]


def run_manual_evaluation():
    results = []
    for item in EVAL_SET:
        chunks = retrieve(item["question"])
        prompt = build_prompt(item["question"], chunks)
        response = groq_client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
        )
        answer = response.choices[0].message.content
        results.append({"question": item["question"], "answer": answer, "expected": item["expected"]})

    for r in results:
        print(f"Q: {r['question']}\nExpected: {r['expected']}\nGot: {r['answer']}\n")
    print(
        "Score each row manually as Correct / Partially Correct / Wrong, then "
        "compute: accuracy = correct_count / len(EVAL_SET) * 100"
    )
    return results


# ---------------------------------------------------------------------------
# Q6: ragas evaluation
# ---------------------------------------------------------------------------
def run_ragas_evaluation():
    from datasets import Dataset
    from ragas import evaluate
    from ragas.metrics import faithfulness, answer_relevancy

    questions, answers, contexts = [], [], []
    for item in EVAL_SET:
        chunks = retrieve(item["question"])
        prompt = build_prompt(item["question"], chunks)
        response = groq_client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
        )
        questions.append(item["question"])
        answers.append(response.choices[0].message.content)
        contexts.append([c["text"] for c in chunks])

    dataset = Dataset.from_dict({"question": questions, "answer": answers, "contexts": contexts})
    scores = evaluate(dataset, metrics=[faithfulness, answer_relevancy])
    print(scores)
    return scores


if __name__ == "__main__":
    print(
        "This file defines a FastAPI app. Run it with:\n"
        "  uvicorn day5_fastapi_rag:app --reload\n"
        "Then use /ingest, /chat, and /chat/stream.\n"
        "For Q5/Q6 evaluation, call run_manual_evaluation() or "
        "run_ragas_evaluation() directly after ingesting a document."
    )
