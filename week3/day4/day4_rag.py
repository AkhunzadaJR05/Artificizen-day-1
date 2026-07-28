"""
Day 4: RAG - Retrieval-Augmented Generation
Intern: Abdul Ahad | Artificizen
"""

import os
from dotenv import load_dotenv
from groq import Groq
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

load_dotenv()

groq_client = Groq(api_key=os.environ["GROQ_API_KEY"])
embed_model = SentenceTransformer("all-MiniLM-L6-v2")
qdrant = QdrantClient(":memory:")
COLLECTION = "week3_rag_docs"

qdrant.create_collection(
    collection_name=COLLECTION,
    vectors_config=VectorParams(size=384, distance=Distance.COSINE),
)


def ask(prompt, system=None, model="llama-3.3-70b-versatile", temperature=0.7, max_tokens=512):
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    response = groq_client.chat.completions.create(
        model=model, messages=messages, temperature=temperature, max_tokens=max_tokens
    )
    return response.choices[0].message.content


# ---------------------------------------------------------------------------
# Q1: chunk_text
# ---------------------------------------------------------------------------
def chunk_text(text, chunk_size=500, overlap=50):
    """
    Splits `text` into overlapping chunks of `chunk_size` characters,
    stepping forward by (chunk_size - overlap) each time.
    """
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    chunks = []
    start = 0
    step = chunk_size - overlap
    while start < len(text):
        chunk = text[start:start + chunk_size]
        chunks.append(chunk)
        start += step
    return chunks


def q1_demo():
    sample_doc = "Abdul Ahad is testing the chunking function. " * 300  # ~3000 words worth of text
    chunks = chunk_text(sample_doc, chunk_size=500, overlap=50)
    print(f"Produced {len(chunks)} chunks from a document of {len(sample_doc)} characters.")


# ---------------------------------------------------------------------------
# Q2: load, chunk, embed, store with metadata
# ---------------------------------------------------------------------------
def ingest_file(filepath, chunk_size=500, overlap=50):
    """
    Loads a plain text file, chunks it, embeds every chunk, and stores it
    in Qdrant with source filename and chunk index as payload metadata.
    """
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    chunks = chunk_text(text, chunk_size=chunk_size, overlap=overlap)
    embeddings = embed_model.encode(chunks)

    filename = os.path.basename(filepath)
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
    return len(chunks)


# ---------------------------------------------------------------------------
# Q3: retrieve
# ---------------------------------------------------------------------------
def retrieve(query, collection=COLLECTION, top_k=3):
    query_vector = embed_model.encode([query])[0].tolist()
    results = qdrant.query_points(
        collection_name=collection,
        query=query_vector,
        limit=top_k,
    ).points
    return [{"text": r.payload["text"], "source": r.payload["source"],
              "chunk_index": r.payload["chunk_index"], "score": r.score} for r in results]


# ---------------------------------------------------------------------------
# Q4: build_prompt
# ---------------------------------------------------------------------------
def build_prompt(query, chunks):
    context_block = "\n\n".join(
        f"[{i + 1}] {chunk['text']}" for i, chunk in enumerate(chunks)
    )
    return (
        f"Context:\n{context_block}\n\n"
        f"Question: {query}\n\n"
        f"Answer using only the context above. If the answer is not in the "
        f"context, say: I don't know."
    )


# ---------------------------------------------------------------------------
# Q5: wire it together
# ---------------------------------------------------------------------------
def rag_answer(query, top_k=3):
    chunks = retrieve(query, top_k=top_k)
    prompt = build_prompt(query, chunks)
    answer = ask(prompt, temperature=0)
    return answer, chunks


def q5_demo(sample_filepath):
    ingest_file(sample_filepath)

    questions = [
        "What is Career Bird?",           # answerable from a sample doc about Career Bird
        "What tools does the RAG pipeline use?",  # answerable
        "What is the capital of France?",  # not in context, expect "I don't know"
    ]
    for q in questions:
        answer, chunks = rag_answer(q)
        print(f"Q: {q}\nA: {answer}\n")


# ---------------------------------------------------------------------------
# Q6: hallucination test — with vs without RAG context
# ---------------------------------------------------------------------------
def q6_hallucination_test(query):
    rag_ans, _ = rag_answer(query)
    raw_ans = ask(query, temperature=0)

    print(f"Question: {query}")
    print(f"\nRAG answer (grounded in retrieved context):\n{rag_ans}")
    print(f"\nRaw Groq answer (no context):\n{raw_ans}")
    print(
        "\nObservation: the raw answer is more likely to guess or generalise "
        "when it has no source document to draw from, while the RAG answer "
        "either quotes something traceable to the retrieved chunks or "
        "explicitly says it doesn't know, which is safer for anything "
        "specific to internal documents like Career Bird's architecture."
    )


if __name__ == "__main__":
    print("=== Q1 ===")
    q1_demo()

    sample_path = os.path.join(os.getcwd(), "sample_doc.txt")
    with open(sample_path, "w") as f:
        f.write(
            "Career Bird is a research and opportunity aggregation platform "
            "built by Abdul Ahad as his final year project, incubated at BIC "
            "IMSciences. It ingests opportunities from sources including "
            "jobs.ac.uk, UKRI, CORDIS, and NSF. The RAG pipeline used in this "
            "training uses Groq for generation, sentence-transformers for "
            "embeddings, and Qdrant as the vector database.\n"
        )

    print("\n=== Q2 ===")
    n_chunks = ingest_file(sample_path)
    print(f"Ingested {n_chunks} chunks from {sample_path}")

    print("\n=== Q3 ===")
    results = retrieve("What is Career Bird?")
    for r in results:
        print(r)

    print("\n=== Q4 ===")
    prompt = build_prompt("What is Career Bird?", results)
    print(prompt)

    print("\n=== Q5 ===")
    q5_demo(sample_path)

    print("\n=== Q6 ===")
    q6_hallucination_test("What tools does the RAG pipeline use?")
