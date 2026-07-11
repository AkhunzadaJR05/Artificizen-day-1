"""Day 1 - FastAPI Basics. Run: uvicorn main:app --reload"""
from fastapi import FastAPI, HTTPException, status

app = FastAPI(title="Day 1 - Basics")

FAKE_ITEMS = [{"item_id": i, "name": f"item-{i}"} for i in range(1, 21)]


# Q1: root route
@app.get("/")
def root():
    return {"message": "Hello, Artificizen"}


# Q2 + Q4: typed path param; 404 for ids above 100
@app.get("/users/{user_id}")
def read_user(user_id: int):
    if user_id > 100:
        raise HTTPException(status_code=404, detail=f"User {user_id} not found")
    return {"user_id": user_id}


# Q3: query params -> pagination
@app.get("/items")
def read_items(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit, "items": FAKE_ITEMS[skip: skip + limit]}


# Q5: POST returning 201
@app.post("/ping", status_code=status.HTTP_201_CREATED)
def ping():
    return {"status": "created"}
