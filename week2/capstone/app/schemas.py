"""
DAY 2 — Pydantic schemas for User (API layer).
Pattern of the week: Create schema (input) vs Read schema (output).

Before starting, do drills/day2_manual_validation.py — you'll implement the
same rules by hand first, then watch Pydantic replace them in a few lines.
"""

# TODO(Day 2): imports
# from pydantic import BaseModel, Field, field_validator, ConfigDict
# from typing import Optional

# TODO(Day 2): Address nested model — city: str, country: str

# TODO(Day 2): UserCreate
#   name: str
#   email: str  -> Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")   (v2 uses `pattern`, not `regex`!)
#   age: int    -> Field(ge=18, le=120)
#   address: Optional[Address] = None
#
#   @field_validator("name") to reject names containing digits.
#   Reuse the logic from your drill.

# TODO(Day 2): UserRead — same public fields + id: int
#   model_config = ConfigDict(from_attributes=True)   # Day 3: lets Pydantic read ORM objects
#   NOTE: never include the password/hashed_password in a Read schema.

# TODO(Day 2): ItemCreate (name, price, in_stock) and ItemRead (+ created_at)
#   — either here or in a schemas/item.py; use response_model on the routes.

# TODO(Day 4): UserRegister (username + password) for /auth/register,
#   and a Token schema: access_token: str, token_type: str = "bearer"
"""
DAY 2 / DAY 6 — Pydantic schemas for Task.
"""

# TODO(Day 2): TaskCreate — title: str (Field min_length=1, max_length=100),
#   description: Optional[str] = None

# TODO(Day 6): full capstone version:
# from enum import Enum
# class TaskStatus(str, Enum):
#     pending = "pending"
#     in_progress = "in_progress"
#     done = "done"
#
# TaskCreate: title, description, status: TaskStatus = TaskStatus.pending,
#             due_date: Optional[date] = None
# TaskRead:   + id, owner_id; model_config = ConfigDict(from_attributes=True)
# TaskUpdate: all fields Optional (partial update for PUT/PATCH)
