"""
Day 4 — hashing + JWT + get_current_user. Fill the TODOs.
TEST hash/verify in a plain `python` shell before wiring into routes.
"""

# Q1 — hashing
# from passlib.context import CryptContext
# pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")
# def hash_password(p: str) -> str: return pwd.hash(p)
# def verify_password(plain: str, hashed: str) -> bool: return pwd.verify(plain, hashed)

# Q3/Q4 — JWT
# from datetime import datetime, timedelta, timezone
# from jose import jwt, JWTError
# from fastapi import Depends, HTTPException, status
# from fastapi.security import OAuth2PasswordBearer
# import config
#
# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")   # must match the token route path
#
# def create_access_token(data: dict) -> str:
#     to_encode = data.copy()
#     to_encode["exp"] = datetime.now(timezone.utc) + timedelta(
#         minutes=config.ACCESS_TOKEN_EXPIRE_MINUTES)
#     return jwt.encode(to_encode, config.SECRET_KEY, algorithm=config.ALGORITHM)
#
# def get_current_user(token: str = Depends(oauth2_scheme), db=...):
#     cred_exc = HTTPException(status.HTTP_401_UNAUTHORIZED, "Could not validate",
#                              headers={"WWW-Authenticate": "Bearer"})
#     try:
#         payload = jwt.decode(token, config.SECRET_KEY, algorithms=[config.ALGORITHM])
#         username = payload.get("sub")
#         if username is None: raise cred_exc
#     except JWTError:
#         raise cred_exc
#     # TODO: fetch user from DB by username; if None -> raise cred_exc; return user

# Q6 — role guard
# def require_admin(user = Depends(get_current_user)):
#     if user.role != "admin":
#         raise HTTPException(status.HTTP_403_FORBIDDEN, "Admins only")
#     return user
