# Day 4 — Authentication & Security (JWT)

**No CampusX video — use the official docs page:**
👉 https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/  (read fully once, then adapt)

**Do the paper trace first** (see `AUTH_TRACE.md`) — 10 steps in your own words.
Auth bugs come from a fuzzy mental model, so build the model before the code.

**Order:** `security.py` (test hashing in isolation!) → `models.py`/`schemas.py` → `main.py`.

> ⚠️ Traps: never store plaintext passwords; the token travels in the
> `Authorization: Bearer <token>` header; a wrong/expired token must return 401.

## Practice questions
- [ ] Q1: `hash_password()` / `verify_password()` — test in a plain shell first
- [ ] Q2: `POST /auth/register` — hash before saving
- [ ] Q3: `POST /auth/token` with `OAuth2PasswordRequestForm` returns a JWT
- [ ] Q4: `get_current_user` — decode header token → user or 401
- [ ] Q5: protect `GET /users/me`; log in via the `/docs` Authorize button
- [ ] Q6: `role` field + `require_admin` (403) on `DELETE /users/{id}`
