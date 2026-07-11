"""Day 2 - Pydantic v2 schemas."""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, field_validator


# Q4: nested model
class Address(BaseModel):
    city: str
    country: str


# Q1 + Q2 + Q4 + Q5
class UserCreate(BaseModel):
    name: str
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")  # Q2
    age: int = Field(ge=18, le=120)                             # Q2
    address: Optional[Address] = None                           # Q4

    @field_validator("name")                                    # Q5
    @classmethod
    def name_has_no_digits(cls, v: str) -> str:
        if any(ch.isdigit() for ch in v):
            raise ValueError("name cannot contain numbers")
        return v


# Q3: read schema adds id
class UserRead(BaseModel):
    id: int
    name: str
    email: str
    age: int
    address: Optional[Address] = None


# Q6: item schemas; read adds created_at
class ItemCreate(BaseModel):
    name: str
    price: float
    in_stock: bool = True


class ItemRead(ItemCreate):
    created_at: datetime
