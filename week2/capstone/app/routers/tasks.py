"""Capstone - Task CRUD. Every query is filtered by the current user's id:
ownership is enforced server-side; the client is never trusted with owner_id."""
from typing import Optional

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import models, schemas, security
from app.database import get_db

router = APIRouter()


def notify_task_created(username: str, title: str):
    print(f"[notification] {username}: task '{title}' created")


def _get_owned_task(task_id: int, user: models.User, db: Session) -> models.Task:
    task = db.query(models.Task).filter(
        models.Task.id == task_id,
        models.Task.owner_id == user.id).first()
    if task is None:
        # 404, not 403: don't reveal that someone else's task exists
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Task not found")
    return task


@router.post("/", response_model=schemas.TaskRead, status_code=201)
def create_task(body: schemas.TaskCreate, background: BackgroundTasks,
                current: models.User = Depends(security.get_current_user),
                db: Session = Depends(get_db)):
    task = models.Task(**body.model_dump(), owner_id=current.id)
    db.add(task); db.commit(); db.refresh(task)
    background.add_task(notify_task_created, current.username, task.title)
    return task


@router.get("/", response_model=list[schemas.TaskRead])
def list_tasks(status_filter: Optional[schemas.TaskStatus] = None,
               skip: int = 0, limit: int = 10,
               current: models.User = Depends(security.get_current_user),
               db: Session = Depends(get_db)):
    q = db.query(models.Task).filter(models.Task.owner_id == current.id)
    if status_filter is not None:
        q = q.filter(models.Task.status == status_filter.value)
    return q.offset(skip).limit(limit).all()


@router.get("/{task_id}", response_model=schemas.TaskRead)
def get_task(task_id: int,
             current: models.User = Depends(security.get_current_user),
             db: Session = Depends(get_db)):
    return _get_owned_task(task_id, current, db)


@router.put("/{task_id}", response_model=schemas.TaskRead)
def update_task(task_id: int, body: schemas.TaskUpdate,
                current: models.User = Depends(security.get_current_user),
                db: Session = Depends(get_db)):
    task = _get_owned_task(task_id, current, db)
    for key, value in body.model_dump(exclude_unset=True).items():
        setattr(task, key, value)
    db.commit(); db.refresh(task)
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int,
                current: models.User = Depends(security.get_current_user),
                db: Session = Depends(get_db)):
    task = _get_owned_task(task_id, current, db)
    db.delete(task); db.commit()
    return None
