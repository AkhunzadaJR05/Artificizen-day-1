"""Day 4 - User with auth fields."""
from sqlalchemy import Column, Integer, String
from database import Base


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)          # never plaintext
    role = Column(String, default="user")     # Q6
