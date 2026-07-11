# Week 2 — FastAPI (Artificizen Internship)

My Week 2 training work: five days of FastAPI practice plus the end-of-week
capstone. Each `dayN-*` folder holds that day's practice-question answers and
runs on its own. The `capstone/` folder is the cumulative Task Management API
that is the week's acceptance check.

## Repo layout

| Folder | What's in it |
|--------|--------------|
| `day1-basics/` | Routing, path/query params, status codes, HTTPException |
| `day2-pydantic/` | Pydantic schemas, validation, response models |
| `day3-database/` | SQLAlchemy, get_db dependency, CRUD |
| `day4-auth/` | Password hashing, JWT, get_current_user, roles |
| `day5-structure/` | Routers, middleware, CORS, error handler, pytest |
| `capstone/` | Full Task Management API (auth + tasks + tests) |
| `JOURNEY.md` | Daily log — what I built, what broke, what I learned |

## How to run any day

```bash
python -m venv venv
venv\Scripts\activate            # Windows  (source venv/bin/activate on Mac/Linux)
pip install -r requirements.txt

cd day1-basics                   # or any day
uvicorn main:app --reload
```

Then open http://127.0.0.1:8000/docs and test every endpoint from the browser.

For the capstone:
```bash
cd capstone
copy .env.example .env           # cp on Mac/Linux
uvicorn app.main:app --reload
pytest -q
```

## Progress

- [ ] Day 1 — basics
- [ ] Day 2 — pydantic
- [ ] Day 3 — database
- [ ] Day 4 — auth
- [ ] Day 5 — structure & tests
- [ ] Capstone — Task API, /docs working, 5+ tests passing

Each folder has its own README with the exact practice questions and which
CampusX video / official-docs page to use for it.
