"""Day 3 - API schemas (never expose SQLAlchemy models directly)."""
from pydantic import BaseModel, ConfigDict


class UserCreate(BaseModel):
    name: str
    email: str


class UserRead(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool
    model_config = ConfigDict(from_attributes=True)   # read from ORM objects


class PostCreate(BaseModel):
    title: str


class PostRead(BaseModel):
    id: int
    title: str
    owner_id: int
    model_config = ConfigDict(from_attributes=True)
