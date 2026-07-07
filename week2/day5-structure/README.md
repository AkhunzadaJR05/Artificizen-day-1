# Day 5 — Routers, Middleware, Error Handling & Testing

**No CampusX video — use these official pages (5-min reads each):**
- Routers: https://fastapi.tiangolo.com/tutorial/bigger-applications/
- Errors: https://fastapi.tiangolo.com/tutorial/handling-errors/
- Testing: https://fastapi.tiangolo.com/tutorial/testing/

**Order:** split routes into `routers/` → wire middleware/CORS/handler in `main.py` → write `tests/`.
Run app: `uvicorn main:app --reload`  ·  Run tests: `pytest -q`

## Practice questions
- [ ] Q1: split into `routers/users.py` + `routers/auth.py`, `include_router` with prefix/tags
- [ ] Q2: middleware logging method, path, status code
- [ ] Q3: `CORSMiddleware` allowing `http://localhost:3000` only
- [ ] Q4: global `HTTPException` handler → `{"error": true, "detail": ..., "status": ...}`
- [ ] Q5: background task on `POST /users` that "sends a welcome email" (print)
- [ ] Q6: 3+ pytest tests — create success, duplicate → 409, protected route without token → 401
