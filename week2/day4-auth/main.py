"""Day 4 - auth routes. Run: uvicorn main:app --reload; use Authorize in /docs."""
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from database import Base, engine, get_db
import models
import schemas
import security

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Day 4 - Auth")


# Q2
@app.post("/auth/register", response_model=schemas.UserRead, status_code=201)
def register(body: schemas.UserRegister, db: Session = Depends(get_db)):
    exists = db.query(models.User).filter(
        models.User.username == body.username).first()
    if exists:
        raise HTTPException(status.HTTP_409_CONFLICT, "Username already taken")
    user = models.User(username=body.username,
                       hashed_password=security.hash_password(body.password))
    db.add(user); db.commit(); db.refresh(user)
    return user


# Q3
@app.post("/auth/token", response_model=schemas.Token)
def login(form: OAuth2PasswordRequestForm = Depends(),
          db: Session = Depends(get_db)):
    user = db.query(models.User).filter(
        models.User.username == form.username).first()
    if user is None or not security.verify_password(form.password,
                                                    user.hashed_password):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED,
                            "Incorrect username or password",
                            headers={"WWW-Authenticate": "Bearer"})
    return {"access_token": security.create_access_token({"sub": user.username}),
            "token_type": "bearer"}


# Q5
@app.get("/users/me", response_model=schemas.UserRead)
def me(current=Depends(security.get_current_user)):
    return current


# Q6
@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, _admin=Depends(security.require_admin),
                db: Session = Depends(get_db)):
    obj = db.query(models.User).filter(models.User.id == user_id).first()
    if obj is None:
        raise HTTPException(404, "User not found")
    db.delete(obj); db.commit()
    return None
