from typing import List

from fastapi import FastAPI, UploadFile, File
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from app import rag_core

app = FastAPI(title="Document Q&A Chatbot API", version="1.0.0")


class ChatRequest(BaseModel):
    session_id: str
    query: str


class ChatResponse(BaseModel):
    answer: str
    sources: List[dict]


@app.post("/ingest")
async def ingest(file: UploadFile = File(...)):
    raw = await file.read()

    if file.filename.lower().endswith(".pdf"):
        import pymupdf4llm
        import tempfile

        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
            tmp.write(raw)
            tmp_path = tmp.name
        text = pymupdf4llm.to_markdown(tmp_path)
    else:
        text = raw.decode("utf-8")

    chunk_count = rag_core.ingest_text(text, file.filename)
    return {"status": "ok", "filename": file.filename, "chunks_ingested": chunk_count}


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    result = rag_core.answer_query(request.session_id, request.query)
    return ChatResponse(answer=result["answer"], sources=result["sources"])


@app.post("/chat/stream")
async def chat_stream(request: ChatRequest):
    return StreamingResponse(
        rag_core.stream_answer(request.query), media_type="text/plain"
    )


@app.get("/health")
async def health():
    return {"status": "ok"}
