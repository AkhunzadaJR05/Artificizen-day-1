"""
DAY 5 — Shared test fixtures.

Key idea: tests should use a SEPARATE database (in-memory SQLite) by
overriding the get_db dependency, so `pytest` never touches app.db.
"""

# TODO(Day 5):
# import pytest
# from fastapi.testclient import TestClient
# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker
# from sqlalchemy.pool import StaticPool
#
# from app.main import app
# from app.database import Base, get_db
#
# engine = create_engine("sqlite://",  # in-memory
#                        connect_args={"check_same_thread": False},
#                        poolclass=StaticPool)
# TestingSessionLocal = sessionmaker(bind=engine)
#
# def override_get_db():
#     db = TestingSessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()
#
# app.dependency_overrides[get_db] = override_get_db
#
# @pytest.fixture()
# def client():
#     Base.metadata.create_all(bind=engine)
#     yield TestClient(app)
#     Base.metadata.drop_all(bind=engine)   # clean slate per test
#
# @pytest.fixture()
# def auth_headers(client):
#     """Register + login a user, return {'Authorization': 'Bearer <token>'}."""
#     client.post("/auth/register", json={"username": "u1", "password": "pw123456"})
#     r = client.post("/auth/token", data={"username": "u1", "password": "pw123456"})
#     return {"Authorization": f"Bearer {r.json()['access_token']}"}
