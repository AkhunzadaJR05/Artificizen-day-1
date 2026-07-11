"""Day 5 - the three required tests. Run: pytest -q"""
from fastapi.testclient import TestClient
from main import app  # noqa
from routers.users import USERS

client = TestClient(app)


def setup_function():
    USERS.clear()          # clean state per test


def test_create_user_success():
    r = client.post("/users/", json={"email": "a@x.com", "name": "Usama"})
    assert r.status_code == 201
    assert r.json()["email"] == "a@x.com"


def test_duplicate_email_conflict():
    client.post("/users/", json={"email": "a@x.com", "name": "Usama"})
    r = client.post("/users/", json={"email": "a@x.com", "name": "Usama"})
    assert r.status_code == 409
    assert r.json()["error"] is True          # global handler shape (Q4)


def test_protected_route_requires_token():
    r = client.get("/users/me")               # no Authorization header
    assert r.status_code == 401
