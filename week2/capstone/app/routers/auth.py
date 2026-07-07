"""
DAY 4 — Auth routes: register + token.
DAY 5 — This router gets registered in main.py with prefix="/auth", tags=["auth"].
"""

# TODO(Day 4/5): router = APIRouter()

# TODO(Day 4): POST /register
#   - accept username + password (Pydantic schema)
#   - 409 if username already exists
#   - hash_password() before saving — NEVER store plaintext
#   - return the created user via a Read schema (no password field!)

# TODO(Day 4): POST /token
#   - form_data: OAuth2PasswordRequestForm = Depends()
#     (this is why python-multipart is in requirements.txt)
#   - look up user, verify_password() — 401 with
#     headers={"WWW-Authenticate": "Bearer"} on failure
#   - return {"access_token": create_access_token({"sub": user.username}),
#             "token_type": "bearer"}
#   - After this works, the "Authorize" button in /docs will log you in.
