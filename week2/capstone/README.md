# Capstone — Task Management REST API

The week's acceptance check. Everything from Days 1–5 combined.
Acceptance = a working Swagger UI at `/docs` with all endpoints, plus 5+ passing tests.

## Run
```bash
copy .env.example .env        # cp on Mac/Linux ; never commit the real .env
uvicorn app.main:app --reload
pytest -q
```

## Requirements (from the plan)
- [ ] User registration + login, hashed passwords, JWT auth
- [ ] Task model: title, description, status (pending/in_progress/done), due_date, owner_id (FK)
- [ ] Task CRUD: create, read (single + list filtered by status), update, delete
- [ ] A user can only see/modify THEIR OWN tasks (enforced via get_current_user)
- [ ] SQLAlchemy + SQLite with get_db dependency
- [ ] Routes split into routers/auth.py + routers/tasks.py, registered in main.py
- [ ] CORS for localhost + global JSON error handler
- [ ] 5+ pytest tests: register, login, create task, fetch tasks, unauthorized access

## Build order
1. `config.py` + `database.py` (done-ish — read them) → `models.py` → `schemas.py`
2. `security.py` (hashing, JWT, get_current_user)
3. `routers/auth.py` (register, token) → `routers/tasks.py` (CRUD, ownership)
4. `main.py` (register routers, CORS, error handler)
5. `tests/` (conftest sets up an in-memory test DB; fill test_main.py)

Files are scaffolds with TODO markers. `config.py` and `database.py` are the most
complete — start there to see the shape, then follow the TODOs outward.
