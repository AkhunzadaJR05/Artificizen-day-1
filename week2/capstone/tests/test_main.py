"""
DAY 5 — first three tests (plan requirement).
DAY 6 — extend to the capstone's 5+ tests.

Run: pytest -q
"""

# --- Day 5: the three required tests ---------------------------------------

# TODO(Day 5): test_create_user_success(client)
#   POST /auth/register -> assert 200/201 and response contains username, NO password

# TODO(Day 5): test_duplicate_email_conflict(client)
#   register same user twice -> assert second call returns 409

# TODO(Day 5): test_protected_route_requires_token(client)
#   GET /users/me with no Authorization header -> assert 401


# --- Day 6: capstone flow tests ---------------------------------------------

# TODO(Day 6): test_login_returns_token(client)
#   -> assert access_token present and token_type == "bearer"

# TODO(Day 6): test_create_and_fetch_task(client, auth_headers)
#   POST /tasks then GET /tasks -> the created task appears, owner enforced

# TODO(Day 6): test_cannot_see_other_users_tasks(client)
#   register TWO users; user A creates a task; user B's GET /tasks is empty
#   and GET /tasks/{a_task_id} as B returns 404.
#   This test proves the capstone's core security requirement.
