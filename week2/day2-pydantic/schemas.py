"""
Day 2 — Pydantic schemas. Fill the TODOs.
"""

# TODO: imports
# from pydantic import BaseModel, Field, field_validator
# from typing import Optional
# from datetime import datetime


# Q4: nested model — do this first, UserCreate uses it.
# class Address(BaseModel):
#     city: str
#     country: str


# Q1 + Q2 + Q4 + Q5: UserCreate
# class UserCreate(BaseModel):
#     name: str
#     email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")   # Q2  (v2: pattern, not regex)
#     age: int = Field(ge=18, le=120)                              # Q2
#     address: Optional[Address] = None                            # Q4
#
#     @field_validator("name")                                     # Q5
#     @classmethod
#     def name_no_digits(cls, v: str) -> str:
#         # TODO: if any(ch.isdigit() for ch in v): raise ValueError("name cannot contain numbers")
#         return v


# Q3: UserRead — same public fields + id
# class UserRead(BaseModel):
#     id: int
#     name: str
#     email: str
#     age: int


# Q6: Item schemas
# class ItemCreate(BaseModel):
#     name: str
#     price: float
#     in_stock: bool = True
#
# class ItemRead(ItemCreate):
#     created_at: datetime
