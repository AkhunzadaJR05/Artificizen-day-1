"""
Day 3 — SQLAlchemy models (the DB tables). Fill the TODOs.
"""

# TODO:
# from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
# from sqlalchemy.orm import relationship
# from database import Base
#
# class User(Base):                          # Q1
#     __tablename__ = "users"
#     id = Column(Integer, primary_key=True, index=True)
#     name = Column(String, index=True)
#     email = Column(String, unique=True, index=True)
#     is_active = Column(Boolean, default=True)
#     posts = relationship("Post", back_populates="owner")   # Q6
#
# class Post(Base):                          # Q6
#     __tablename__ = "posts"
#     id = Column(Integer, primary_key=True, index=True)
#     title = Column(String)
#     owner_id = Column(Integer, ForeignKey("users.id"))
#     owner = relationship("User", back_populates="posts")
