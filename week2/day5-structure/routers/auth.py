"""Day 5 - auth router placeholder (full JWT auth lives in day4 and the capstone)."""
from fastapi import APIRouter

router = APIRouter()


@router.post("/token")
def token_stub():
    return {"access_token": "demo", "token_type": "bearer"}
