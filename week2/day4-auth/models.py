"""Day 4 — User model with auth fields. Fill the TODOs."""
# from sqlalchemy import Column, Integer, String
# from database import Base
#
# class User(Base):
#     __tablename__ = "users"
#     id = Column(Integer, primary_key=True, index=True)
#     username = Column(String, unique=True, index=True)
#     hashed_password = Column(String)              # NEVER store plaintext
#     role = Column(String, default="user")         # Q6: for require_admin
