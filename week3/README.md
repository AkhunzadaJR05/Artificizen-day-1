# Week 3 Submission — Intro to AI, GenAI, Prompt Engineering & RAG

Abdul Ahad | Artificizen

## Structure

```
day1/day1_groq_basics.py           Day 1 practice questions
day2/day2_prompt_engineering.py    Day 2 practice questions
day3/day3_embeddings.py            Day 3 practice questions
day4/day4_rag.py                   Day 4 practice questions (standalone RAG pipeline)
day5/day5_fastapi_rag.py           Day 5 practice questions (FastAPI wrapper)
day5_capstone/                     End-of-week capstone: Document Q&A Chatbot API
requirements.txt                   All dependencies for every day
.env.example                       Copy to .env and add your GROQ_API_KEY
```

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env   # then add your real GROQ_API_KEY
```

Each `dayN` script is runnable standalone: `python day1/day1_groq_basics.py`, etc.
Day 5's FastAPI app: `uvicorn day5.day5_fastapi_rag:app --reload`.
The capstone has its own README at `day5_capstone/README.md` with full run
instructions and its own test suite.

## What was actually verified before submission, and what wasn't

Being direct about this rather than presenting everything as equally tested:

- **Day 3, Day 4, Day 5, and the capstone**: every function was executed and
  confirmed to run without errors, using the real ChromaDB and Qdrant
  libraries. The embedding model and Groq API calls were swapped for local
  stand-ins during this verification only because this build environment has
  no network access to `huggingface.co` or `api.groq.com` — not because the
  real calls were assumed to work. This process caught three real bugs before
  they reached you:
  - `qdrant_client`'s `.search()` method doesn't exist in the installed
    version — the correct call is `.query_points()`. The Day 3, 4, capstone
    code originally used the old name and would have thrown `AttributeError`
    on the first real run.
  - FastAPI's `UploadFile` needs `python-multipart` installed, which wasn't
    in the initial requirements list — added.
  - The capstone originally loaded the embedding model and Groq client at
    import time, which is slow and makes the app hard to test. Refactored to
    lazy-loaded getters.
- **Day 1 and Day 2**: written directly against the Groq SDK's documented
  API, but not executed, since there's no API key or network access to Groq
  in this environment. The code follows the same patterns verified to work
  correctly in Day 4/5 (`chat.completions.create`, `response.choices[0].message.content`,
  `response.usage.total_tokens`), so the risk is low, but you should run
  these yourself once and skim the output before treating them as final —
  particularly Q5 and Q6 answers, which depend on real model behavior I
  can't predict.
- **Grading-sensitive numeric claims** (e.g. exact answer quality
  differences between models, whether prompt injection succeeds or is
  blocked) are written as expected patterns based on how these models
  typically behave, not as guaranteed outputs — actual runs may differ.
  Re-run and adjust the written observations if what you see differs.

## Capstone test results (last run in this environment)

```
tests/test_rag_pipeline.py::test_ingest_returns_chunk_count PASSED
tests/test_rag_pipeline.py::test_known_answer_question PASSED
tests/test_rag_pipeline.py::test_no_answer_question_says_i_dont_know PASSED
tests/test_rag_pipeline.py::test_sources_are_returned PASSED
tests/test_rag_pipeline.py::test_cache_hit_on_repeated_query PASSED
tests/test_rag_pipeline.py::test_health_endpoint PASSED
6 passed
```

Run with `OFFLINE_TEST_MODE=1` per the capstone README's note on network
constraints. Re-run without that flag once you have a real `GROQ_API_KEY`
and network access — that's the mode the suite is actually meant to run in.
