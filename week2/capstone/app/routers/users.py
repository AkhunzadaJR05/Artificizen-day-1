"""Capstone - user routes."""
from fastapi import APIRouter, Depends

from app import models, schemas, security

router = APIRouter()


@router.get("/me", response_model=schemas.UserRead)
def me(current: models.User = Depends(security.get_current_user)):
    return current
