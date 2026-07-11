# Day 2 — Pydantic Models & Validation

**Learn from:** CampusX Video 5 (Pydantic Crash Course, first ~45–60 min), Video 6 (POST / Request Body), Video 7 (PUT & DELETE).
**Then build:** fill the TODOs in `schemas.py` and `main.py`.

Run: `uvicorn main:app --reload` → http://127.0.0.1:8000/docs

> ⚠️ Trap: the videos may show Pydantic v1 syntax (`regex=`, `@validator`).
> You are on Pydantic v2 — use `pattern=` and `@field_validator`. The TODOs use v2.

## Practice questions
- [ ] Q1: `UserCreate` (name, email, age) + `POST /users` that echoes it back
- [ ] Q2: `Field()` — email `pattern`, age between 18 and 120
- [ ] Q3: `UserRead` adds `id`; use `response_model=UserRead`
- [ ] Q4: nested `Address` (city, country) embedded in `UserCreate`
- [ ] Q5: `@field_validator` rejecting names containing numbers
- [ ] Q6: `ItemCreate` / `ItemRead` (name, price, in_stock; read adds created_at) with `response_model`
