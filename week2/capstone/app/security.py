"""
DAY 4 — Password hashing, JWT creation/decoding, get_current_user.

Before starting, do drills/day4_auth_trace.md — write the 10-step flow in
plain English first. Then follow the official FastAPI security tutorial
("OAuth2 with Password and JWT") and adapt it here. Do NOT hand-roll.
"""

# TODO(Day 4): password hashing utilities (test these in isolation first!)
# from passlib.context import CryptContext
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
#
# def hash_password(password: str) -> str: ...
# def verify_password(plain: str, hashed: str) -> bool: ...

# TODO(Day 4): JWT creation
# from datetime import datetime, timedelta, timezone
# from jose import jwt, JWTError
# from app.config import settings
#
# def create_access_token(data: dict) -> str:
#     to_encode = data.copy()
#     expire = datetime.now(timezone.utc) + timedelta(
#         minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
#     to_encode.update({"exp": expire})
#     return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

# TODO(Day 4): OAuth2 scheme — tokenUrl must match your token route:
# from fastapi.security import OAuth2PasswordBearer
# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")

# TODO(Day 4): get_current_user dependency:
#   1. Depends(oauth2_scheme) gives you the raw token string
#   2. jwt.decode(...) — catch JWTError -> raise 401
#   3. read the "sub" claim (username), fetch user from DB -> 401 if missing
#   4. return the user object

# TODO(Day 4): require_admin dependency:
#   depends on get_current_user, raises 403 if user.role != "admin"
