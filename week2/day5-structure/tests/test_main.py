"""
Day 5 Q6 — pytest tests. Fill the TODOs. Run: pytest -q
"""
# from fastapi.testclient import TestClient
# from main import app
# client = TestClient(app)
#
# def test_create_user_success():
#     r = client.post("/users/", json={...})
#     assert r.status_code in (200, 201)
#     assert "password" not in r.json()          # never leak the password
#
# def test_duplicate_email_conflict():
#     client.post("/users/", json={...})          # first time
#     r = client.post("/users/", json={...})      # same again
#     assert r.status_code == 409
#
# def test_protected_route_requires_token():
#     r = client.get("/users/me")                 # no Authorization header
#     assert r.status_code == 401
