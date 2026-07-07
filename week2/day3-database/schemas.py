"""
Day 3 — Pydantic schemas for the DB layer. Fill the TODOs.
from_attributes=True lets Pydantic read data straight off a SQLAlchemy object.
"""

# TODO:
# from pydantic import BaseModel, ConfigDict
#
# class UserCreate(BaseModel):
#     name: str
#     email: str
#
# class UserRead(BaseModel):
#     id: int
#     name: str
#     email: str
#     is_active: bool
#     model_config = ConfigDict(from_attributes=True)   # <-- the ORM bridge
#
# class PostRead(BaseModel):
#     id: int
#     title: str
#     owner_id: int
#     model_config = ConfigDict(from_attributes=True)
