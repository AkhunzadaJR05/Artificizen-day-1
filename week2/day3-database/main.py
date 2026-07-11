"""Day 3 - DB-backed CRUD. Run: uvicorn main:app --reload"""
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import Base, engine, get_db
import models
import schemas

Base.metadata.create_all(bind=engine)   # Q1: create tables

app = FastAPI(title="Day 3 - Database")


# Q2: save to the DB via the injected session
@app.post("/users", response_model=schemas.UserRead, status_code=201)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    obj = models.User(name=user.name, email=user.email)
    db.add(obj)
    db.commit()
    db.refresh(obj)          # reload so obj.id is populated
    return obj


# Q3: 404 when missing
@app.get("/users/{user_id}", response_model=schemas.UserRead)
def get_user(user_id: int, db: Session = Depends(get_db)):
    obj = db.query(models.User).filter(models.User.id == user_id).first()
    if obj is None:
        raise HTTPException(status_code=404, detail="User not found")
    return obj


# Q4: pagination done by the database, not Python slicing
@app.get("/users", response_model=list[schemas.UserRead])
def list_users(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return db.query(models.User).offset(skip).limit(limit).all()


# Q5: 204 No Content
@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    obj = db.query(models.User).filter(models.User.id == user_id).first()
    if obj is None:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(obj)
    db.commit()
    return None


# Q6: posts for a user via the relationship
@app.post("/users/{user_id}/posts", response_model=schemas.PostRead, status_code=201)
def create_post(user_id: int, post: schemas.PostCreate, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    obj = models.Post(title=post.title, owner_id=user_id)
    db.add(obj); db.commit(); db.refresh(obj)
    return obj


@app.get("/users/{user_id}/posts", response_model=list[schemas.PostRead])
def user_posts(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user.posts
