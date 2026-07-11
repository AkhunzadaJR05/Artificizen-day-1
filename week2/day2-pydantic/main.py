"""Day 2 - routes with Pydantic validation. Run: uvicorn main:app --reload"""
from datetime import datetime, timezone
from fastapi import FastAPI
from schemas import UserCreate, UserRead, ItemCreate, ItemRead

app = FastAPI(title="Day 2 - Pydantic")

_next_id = {"user": 1}


# Q1 + Q3: accept UserCreate, respond as UserRead (response_model filters/validates)
@app.post("/users", response_model=UserRead, status_code=201)
def create_user(user: UserCreate):
    uid = _next_id["user"]
    _next_id["user"] += 1
    return UserRead(id=uid, **user.model_dump())


# Q6: created_at always present in the response
@app.post("/items", response_model=ItemRead, status_code=201)
def create_item(item: ItemCreate):
    return ItemRead(created_at=datetime.now(timezone.utc), **item.model_dump())
