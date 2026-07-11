"""Day 5 - users router (in-memory store; DB integration is the capstone's job)."""
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")  # 401 if header missing

USERS: dict[str, dict] = {}


class UserIn(BaseModel):
    email: str
    name: str


def send_welcome_email(email: str):          # Q5: runs AFTER the response is sent
    print(f"[welcome email] -> {email}")


@router.post("/", status_code=201)
def create_user(user: UserIn, background_tasks: BackgroundTasks):
    if user.email in USERS:                   # duplicate -> 409
        raise HTTPException(status.HTTP_409_CONFLICT, "Email already registered")
    USERS[user.email] = user.model_dump()
    background_tasks.add_task(send_welcome_email, user.email)   # Q5
    return {"email": user.email, "name": user.name}


@router.get("/me")
def me(token: str = Depends(oauth2_scheme)):
    # demo protection: reaching here at all requires an Authorization header
    return {"token_seen": True}
