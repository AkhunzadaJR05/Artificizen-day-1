"""
DAY 3 — SQLAlchemy User model (DB layer).
Rule of the week: this class is NEVER returned from a route directly —
routes return Pydantic schemas via response_model.
"""

# TODO(Day 3):
# from sqlalchemy import Column, Integer, String, Boolean
# from sqlalchemy.orm import relationship
# from app.database import Base
#
# class User(Base):
#     __tablename__ = "users"
#     id = Column(Integer, primary_key=True, index=True)
#     name = Column(String, index=True)
#     email = Column(String, unique=True, index=True)
#     is_active = Column(Boolean, default=True)
#
#     # TODO(Day 3): one-to-many to Task/Post:
#     # tasks = relationship("Task", back_populates="owner")

# TODO(Day 4): add auth fields:
#     hashed_password = Column(String)          # never store plaintext!
#     role = Column(String, default="user")     # for require_admin
"""
DAY 3 / DAY 6 — SQLAlchemy Task model (the capstone's core resource).
On Day 3 you can first build this as a simpler "Post" model per the practice
question, then evolve it to the full Task spec on Day 6.
"""

# TODO(Day 3): minimal version with a ForeignKey to users.id
# from sqlalchemy import Column, Integer, String, ForeignKey, Date
# from sqlalchemy.orm import relationship
# from app.database import Base
#
# class Task(Base):
#     __tablename__ = "tasks"
#     id = Column(Integer, primary_key=True, index=True)
#     title = Column(String, index=True)
#     owner_id = Column(Integer, ForeignKey("users.id"))
#     owner = relationship("User", back_populates="tasks")

# TODO(Day 6): full capstone spec:
#     description = Column(String, nullable=True)
#     status = Column(String, default="pending")   # pending / in_progress / done
#     due_date = Column(Date, nullable=True)
# Consider a Python Enum in the Pydantic schema so /docs shows a dropdown.
