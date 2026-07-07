"""
Week 2 capstone — Task Management API.

This file starts minimal (Day 1) and grows through the week.
Search the project for TODO(Day N) to find each day's work.
"""

from fastapi import FastAPI, HTTPException, status

app = FastAPI(title="Artificizen Week 2 — Task API")


# ---------------------------------------------------------------------------
# DAY 1 — Basics: routes, path params, query params, status codes
# These temporary routes live here today; on Day 5 they move into routers/.
# ---------------------------------------------------------------------------

@app.get("/")
def root():
    return {"message": "Hello, Artificizen"}


# TODO(Day 1): GET /users/{user_id} — return the user_id as an int.
#   Then test in /docs what happens when you pass "abc" instead of a number.

# TODO(Day 1): GET /items — query params skip (default 0) and limit (default 10),
#   returning a fake paginated list. Reuse your logic from drills/day1_pagination_validation.py.

# TODO(Day 1): In GET /users/{user_id}, raise HTTPException(status_code=404, detail=...)
#   when user_id > 100.

# TODO(Day 1): POST /ping — returns {"status": "created"} with status_code=201.
#   Hint: @app.post("/ping", status_code=status.HTTP_201_CREATED)

# TODO(Day 1): Open http://127.0.0.1:8000/docs and exercise every route from the browser.


# ---------------------------------------------------------------------------
# DAY 3 — Once database.py is done, call Base.metadata.create_all here
# (or better: in a lifespan handler — see Day 5).
# ---------------------------------------------------------------------------

# TODO(Day 3):
# from app.database import Base, engine
# Base.metadata.create_all(bind=engine)


# ---------------------------------------------------------------------------
# DAY 5 — Routers, middleware, CORS, global error handling, lifespan
# ---------------------------------------------------------------------------

# TODO(Day 5): Register routers and DELETE the temporary Day-1 routes above:
# from app.routers import auth, users, tasks
# app.include_router(auth.router, prefix="/auth", tags=["auth"])
# app.include_router(users.router, prefix="/users", tags=["users"])
# app.include_router(tasks.router, prefix="/tasks", tags=["tasks"])

# TODO(Day 5): Middleware that logs method, path, and response status code:
# @app.middleware("http")
# async def log_requests(request, call_next):
#     response = await call_next(request)
#     print(f"{request.method} {request.url.path} -> {response.status_code}")
#     return response

# TODO(Day 5): CORS — allow http://localhost:3000 only:
# from fastapi.middleware.cors import CORSMiddleware
# app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"],
#                    allow_methods=["*"], allow_headers=["*"])

# TODO(Day 5): Global exception handler for HTTPException returning
# {"error": true, "detail": "...", "status": <code>}.
# Reuse the shape from drills/day5_exceptions.py.
# Hint: from fastapi.responses import JSONResponse
#       @app.exception_handler(HTTPException)

# TODO(Day 5, stretch): lifespan with @asynccontextmanager to create tables on
# startup instead of at import time.
