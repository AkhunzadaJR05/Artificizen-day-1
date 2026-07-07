"""
Day 1 — FastAPI Basics.
Fill each TODO, then test in /docs. Run: uvicorn main:app --reload
"""

from fastapi import FastAPI, HTTPException, status

app = FastAPI(title="Day 1 — Basics")


# Q1 — already done: read it and understand each line.
#   @app.get("/")  = "when a GET request hits the path '/', run this function"
#   the returned dict is automatically converted to JSON.
@app.get("/")
def root():
    return {"message": "Hello, Artificizen"}


# Q2: GET /users/{user_id} — user_id typed as int.
#   TODO: write the route. Then in /docs, send "abc" and observe the 422 response
#   (FastAPI validates the type for you — that's the lesson).
# def read_user(user_id: int): ...


# Q3: GET /items with query params.
#   Any function argument NOT in the path becomes a query param.
#   TODO: def read_items(skip: int = 0, limit: int = 10):
#         make a fake list e.g. [{"item": i} for i in range(1, 21)]
#         return the slice items[skip : skip + limit]


# Q4: 404 when user_id > 100.
#   TODO: inside your Q2 route, before returning:
#   if user_id > 100:
#       raise HTTPException(status_code=404, detail="User not found")


# Q5: POST /ping returning 201.
#   TODO: @app.post("/ping", status_code=status.HTTP_201_CREATED)
#         def ping(): return {"status": "created"}


# Q6: no code — open http://127.0.0.1:8000/docs and click "Try it out"
#     on every endpoint above.
