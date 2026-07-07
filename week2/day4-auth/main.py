"""
Day 4 — auth routes. Fill the TODOs.
Run: uvicorn main:app --reload  → use the "Authorize" button in /docs to log in.
"""
from fastapi import FastAPI  # , Depends, HTTPException, status
# from fastapi.security import OAuth2PasswordRequestForm
# from sqlalchemy.orm import Session
# from database import Base, engine, get_db
# import models, schemas, security

# Base.metadata.create_all(bind=engine)
app = FastAPI(title="Day 4 — Auth")

# Q2: POST /auth/register — hash password, save user, return UserRead (no password!)
# Q3: POST /auth/token — OAuth2PasswordRequestForm; verify; return signed JWT
#     form: OAuth2PasswordRequestForm = Depends()  (needs python-multipart installed)
# Q4: get_current_user lives in security.py — import and use it
# Q5: GET /users/me — Depends(security.get_current_user), returns the current user
# Q6: DELETE /users/{id} — Depends(security.require_admin)
