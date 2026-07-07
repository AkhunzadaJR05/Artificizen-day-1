"""
Day 2 — routes using Pydantic schemas. Fill the TODOs.
Run: uvicorn main:app --reload
"""

from fastapi import FastAPI
# from datetime import datetime
# from schemas import UserCreate, UserRead, ItemCreate, ItemRead

app = FastAPI(title="Day 2 — Pydantic")


# Q1: POST /users accepts UserCreate and returns it back.
#   A Pydantic model as a parameter = FastAPI reads it from the JSON request body.
# @app.post("/users")
# def create_user(user: UserCreate):
#     return user


# Q3: same idea but with response_model so the output always has an id.
# @app.post("/users", response_model=UserRead)
# def create_user(user: UserCreate):
#     # fake an id for now (real DB comes Day 3)
#     return UserRead(id=1, **user.model_dump())


# Q6: POST /items with response_model=ItemRead (created_at always in the response)
# @app.post("/items", response_model=ItemRead)
# def create_item(item: ItemCreate):
#     return ItemRead(created_at=datetime.utcnow(), **item.model_dump())
