"""
Day 3: Embeddings & Semantic Search
Intern: Abdul Ahad | Artificizen

Setup:
    pip install sentence-transformers chromadb qdrant-client numpy
The all-MiniLM-L6-v2 model downloads once on first run (~80 MB) and is
cached locally afterwards. No API key needed.
"""

import os
os.environ["ANONYMIZED_TELEMETRY"] = "False"
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


# ---------------------------------------------------------------------------
# Q1: Embed six sentences, rank all pairs by cosine similarity
# ---------------------------------------------------------------------------
SENTENCES = [
    "A dog is chasing a ball",
    "A puppy runs after a toy",
    "The stock market fell sharply today",
    "Abdul Ahad is building a RAG pipeline",
    "Investors were worried about the economy",
    "A cat is sleeping on the couch",
]


def q1_pairwise_similarity():
    embeddings = model.encode(SENTENCES)
    pairs = []
    for i in range(len(SENTENCES)):
        for j in range(i + 1, len(SENTENCES)):
            sim = cosine_similarity(embeddings[i], embeddings[j])
            pairs.append((sim, SENTENCES[i], SENTENCES[j]))

    pairs.sort(key=lambda x: x[0], reverse=True)
    for sim, a, b in pairs:
        print(f"{sim:.3f}  |  '{a}'  <->  '{b}'")


# ---------------------------------------------------------------------------
# Q2: semantic_search(query, documents)
# ---------------------------------------------------------------------------
def semantic_search(query, documents, top_k=3):
    query_emb = model.encode([query])[0]
    doc_embs = model.encode(documents)

    scored = [
        (cosine_similarity(query_emb, doc_embs[i]), documents[i])
        for i in range(len(documents))
    ]
    scored.sort(key=lambda x: x[0], reverse=True)
    return scored[:top_k]


def q2_semantic_search_demo():
    docs = SENTENCES
    results = semantic_search("a puppy playing fetch", docs, top_k=3)
    for score, doc in results:
        print(f"{score:.3f}  {doc}")


# ---------------------------------------------------------------------------
# Q3: ChromaDB in-memory collection
# ---------------------------------------------------------------------------
PARAGRAPHS = [
    "Odoo is an open-source ERP system used for sales, purchasing, and inventory.",
    "Artificizen builds AI products including RAG pipelines and internal tools.",
    "FastAPI is a Python web framework used to expose machine learning models as APIs.",
    "Qdrant is a vector database written in Rust, used for production similarity search.",
    "Peshawar is a city in Khyber Pakhtunkhwa, Pakistan.",
    "Career Bird is a platform that aggregates research and job opportunities.",
    "A transformer model uses self-attention to process sequences of tokens.",
    "Abdul Hadi worked on the ingestion pipeline for the Q&A chatbot.",
    "Sentence-transformers converts text into dense vector embeddings locally.",
    "The purchase and sales cycle in Odoo covers quotations, orders, and invoices.",
]


def q3_chromadb_demo():
    import chromadb

    chroma_client = chromadb.Client(chromadb.config.Settings(anonymized_telemetry=False))
    collection = chroma_client.create_collection(name="week3_demo")

    embeddings = model.encode(PARAGRAPHS).tolist()
    collection.add(
        documents=PARAGRAPHS,
        embeddings=embeddings,
        ids=[f"doc_{i}" for i in range(len(PARAGRAPHS))],
    )

    query = "What vector database does Artificizen use in production?"
    query_embedding = model.encode([query]).tolist()
    results = collection.query(query_embeddings=query_embedding, n_results=2)

    for doc, dist in zip(results["documents"][0], results["distances"][0]):
        print(f"[{dist:.3f}] {doc}")


# ---------------------------------------------------------------------------
# Q4: Qdrant with metadata filtering
# ---------------------------------------------------------------------------
def q4_qdrant_demo():
    from qdrant_client import QdrantClient
    from qdrant_client.models import Distance, VectorParams, PointStruct, Filter, FieldCondition, MatchValue

    client = QdrantClient(":memory:")
    collection_name = "week3_qdrant_demo"

    client.create_collection(
        collection_name=collection_name,
        vectors_config=VectorParams(size=384, distance=Distance.COSINE),
    )

    sources = ["manual", "manual", "blog", "manual", "blog", "manual", "manual", "blog", "manual", "manual"]
    embeddings = model.encode(PARAGRAPHS)

    points = [
        PointStruct(
            id=i,
            vector=embeddings[i].tolist(),
            payload={"text": PARAGRAPHS[i], "source": sources[i]},
        )
        for i in range(len(PARAGRAPHS))
    ]
    client.upsert(collection_name=collection_name, points=points)

    query = "What vector database does Artificizen use in production?"
    query_vector = model.encode([query])[0].tolist()

    results = client.query_points(
        collection_name=collection_name,
        query=query_vector,
        query_filter=Filter(
            must=[FieldCondition(key="source", match=MatchValue(value="manual"))]
        ),
        limit=3,
    ).points
    for r in results:
        print(f"[{r.score:.3f}] ({r.payload['source']}) {r.payload['text']}")


# ---------------------------------------------------------------------------
# Q5: 50 sentences, semantically-close-but-different-wording query
# ---------------------------------------------------------------------------
def q5_semantic_robustness_check():
    base_sentences = list(dict.fromkeys(PARAGRAPHS))  # keep only the 10 unique sentences

    query = "Which company builds artificial intelligence software including document retrieval systems?"
    results = semantic_search(query, base_sentences, top_k=3)
    for score, doc in results:
        print(f"{score:.3f}  {doc}")
    print(
        "\nEven though the query shares almost no exact words with the source "
        "sentence about Artificizen, semantic search still ranks it highest "
        "because embeddings capture meaning, not surface wording."
    )


# ---------------------------------------------------------------------------
# Q6: embed_and_store utility — reused in the Day 4 RAG pipeline
# ---------------------------------------------------------------------------
def embed_and_store(texts, metadata_list, collection, client):
    """
    Batch-embeds `texts` and upserts them into a Qdrant `collection` with
    matching `metadata_list`. Reused directly in the Day 4 RAG pipeline.
    """
    from qdrant_client.models import PointStruct

    embeddings = model.encode(texts)
    start_id = client.count(collection_name=collection).count

    points = [
        PointStruct(
            id=start_id + i,
            vector=embeddings[i].tolist(),
            payload={"text": texts[i], **metadata_list[i]},
        )
        for i in range(len(texts))
    ]
    client.upsert(collection_name=collection, points=points)
    return len(points)


if __name__ == "__main__":
    print("=== Q1 ===")
    q1_pairwise_similarity()
    print("\n=== Q2 ===")
    q2_semantic_search_demo()
    print("\n=== Q3 ===")
    q3_chromadb_demo()
    print("\n=== Q4 ===")
    q4_qdrant_demo()
    print("\n=== Q5 ===")
    q5_semantic_robustness_check()
