"""
Day 3 — routes backed by a real database. Fill the TODOs.
Run: uvicorn main:app --reload  (an app.db file will appear)
"""

from fastapi import FastAPI  # , Depends, HTTPException, status
# from sqlalchemy.orm import Session
# from database import Base, engine, get_db
# import models, schemas

# Base.metadata.create_all(bind=engine)     # Q1: create tables at startup

app = FastAPI(title="Day 3 — Database")


# Q2: POST /users — save to DB. Remember db.refresh() so the id comes back!
# @app.post("/users", response_model=schemas.UserRead, status_code=201)
# def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
#     obj = models.User(name=user.name, email=user.email)
#     db.add(obj); db.commit(); db.refresh(obj)   # refresh = reload with the new id
#     return obj

# Q3: GET /users/{user_id} — 404 if not found
# @app.get("/users/{user_id}", response_model=schemas.UserRead)
# def get_user(user_id: int, db: Session = Depends(get_db)):
#     obj = db.query(models.User).filter(models.User.id == user_id).first()
#     if obj is None:
#         raise HTTPException(status_code=404, detail="User not found")
#     return obj

# Q4: GET /users — skip/limit on the query
# @app.get("/users", response_model=list[schemas.UserRead])
# def list_users(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
#     return db.query(models.User).offset(skip).limit(limit).all()

# Q5: DELETE /users/{user_id} -> 204
# @app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
# def delete_user(user_id: int, db: Session = Depends(get_db)):
#     obj = db.query(models.User).filter(models.User.id == user_id).first()
#     if obj: db.delete(obj); db.commit()
#     return None

# Q6: GET /users/{user_id}/posts — via the relationship
# @app.get("/users/{user_id}/posts", response_model=list[schemas.PostRead])
# def user_posts(user_id: int, db: Session = Depends(get_db)):
#     user = db.query(models.User).filter(models.User.id == user_id).first()
#     if user is None:
#         raise HTTPException(404, "User not found")
#     return user.posts
