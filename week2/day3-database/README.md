# Day 3 — Database Integration (SQLAlchemy)

**Hardest day. No CampusX video covers this — use the official docs page:**
👉 https://fastapi.tiangolo.com/tutorial/sql-databases/ (keep it open, adapt it)

**Order of work:** `database.py` → `models.py` → `schemas.py` → `main.py`.
Run: `uvicorn main:app --reload` (an `app.db` file appears = tables created).

> ⚠️ Traps today:
> - Forgetting `db.refresh(obj)` after commit → the returned object's `id` is `None`.
> - Returning a SQLAlchemy model directly → use a Pydantic Read schema with `from_attributes=True`.
> - SQLite needs `connect_args={"check_same_thread": False}`.

## Practice questions
- [ ] Q1: `User` model (id, name, email, is_active); `Base.metadata.create_all()`
- [ ] Q2: `get_db` dependency (yield) + `POST /users` saves to DB
- [ ] Q3: `GET /users/{user_id}` from DB, 404 if missing
- [ ] Q4: `GET /users` with skip/limit applied to the query
- [ ] Q5: `DELETE /users/{user_id}` → 204 No Content
- [ ] Q6: `Post` model with ForeignKey to User + `GET /users/{user_id}/posts`
