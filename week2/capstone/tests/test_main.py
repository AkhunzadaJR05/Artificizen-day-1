"""Capstone tests - the 5+ flows the plan requires. Run: pytest -q"""
from tests.conftest import make_auth_headers


def test_register_success(client):
    r = client.post("/auth/register",
                    json={"username": "usama", "password": "secret123"})
    assert r.status_code == 201
    body = r.json()
    assert body["username"] == "usama"
    assert "password" not in body and "hashed_password" not in body


def test_register_duplicate_conflict(client):
    client.post("/auth/register",
                json={"username": "usama", "password": "secret123"})
    r = client.post("/auth/register",
                    json={"username": "usama", "password": "secret123"})
    assert r.status_code == 409
    assert r.json()["error"] is True     # global handler shape


def test_login_returns_token(client):
    client.post("/auth/register",
                json={"username": "usama", "password": "secret123"})
    r = client.post("/auth/token",
                    data={"username": "usama", "password": "secret123"})
    assert r.status_code == 200
    body = r.json()
    assert body["token_type"] == "bearer" and body["access_token"]


def test_protected_route_requires_token(client):
    assert client.get("/users/me").status_code == 401
    assert client.get("/tasks/").status_code == 401


def test_create_and_fetch_task(client):
    headers = make_auth_headers(client)
    r = client.post("/tasks/", headers=headers,
                    json={"title": "Finish week 2", "status": "in_progress"})
    assert r.status_code == 201
    task_id = r.json()["id"]

    r = client.get("/tasks/", headers=headers)
    assert r.status_code == 200
    assert [t["id"] for t in r.json()] == [task_id]

    # filter by status
    r = client.get("/tasks/?status_filter=done", headers=headers)
    assert r.json() == []


def test_cannot_access_other_users_tasks(client):
    headers_a = make_auth_headers(client, "alice", "password1")
    headers_b = make_auth_headers(client, "bob", "password2")

    r = client.post("/tasks/", headers=headers_a, json={"title": "Alice task"})
    task_id = r.json()["id"]

    assert client.get("/tasks/", headers=headers_b).json() == []
    assert client.get(f"/tasks/{task_id}", headers=headers_b).status_code == 404
    assert client.delete(f"/tasks/{task_id}", headers=headers_b).status_code == 404


def test_update_and_delete_own_task(client):
    headers = make_auth_headers(client)
    task_id = client.post("/tasks/", headers=headers,
                          json={"title": "Draft"}).json()["id"]

    r = client.put(f"/tasks/{task_id}", headers=headers,
                   json={"status": "done"})
    assert r.status_code == 200 and r.json()["status"] == "done"

    assert client.delete(f"/tasks/{task_id}",
                         headers=headers).status_code == 204
    assert client.get(f"/tasks/{task_id}", headers=headers).status_code == 404
