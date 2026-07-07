# Day 1 — FastAPI Basics & Setup

**Learn from:** CampusX Videos 1–4 (What is an API / Setup / HTTP Methods / Path & Query Params) at 1.25x.
**Then build:** fill every `TODO` in `main.py`, test each in `/docs`.

Run: `uvicorn main:app --reload` → open http://127.0.0.1:8000/docs

## Practice questions (check off as you finish)
- [ ] Q1: `GET /` returns `{"message": "Hello, Artificizen"}`
- [ ] Q2: `GET /users/{user_id}` returns the id as int — test passing `"abc"`, watch the 422
- [ ] Q3: `GET /items` with query params `skip` (default 0), `limit` (default 10), fake paginated list
- [ ] Q4: raise `HTTPException(404)` when `user_id > 100`
- [ ] Q5: `POST /ping` returns status 201 with `{"status": "created"}`
- [ ] Q6: test all endpoints in the `/docs` Swagger UI
