"""
DAY 6 — Capstone: Task CRUD with server-side ownership enforcement.
Registered in main.py with prefix="/tasks", tags=["tasks"].

THE core capstone rule: a user can only see and modify THEIR OWN tasks.
Every route below therefore depends on get_current_user, and every DB query
filters by owner_id — the client is never trusted to send owner_id.
"""

# TODO(Day 6): router = APIRouter()

# TODO(Day 6): POST /
#   current_user = Depends(get_current_user)
#   Task(**task_in.model_dump(), owner_id=current_user.id)

# TODO(Day 6): GET / — list MY tasks, optional ?status= filter + skip/limit:
#   q = db.query(Task).filter(Task.owner_id == current_user.id)
#   if status: q = q.filter(Task.status == status)

# TODO(Day 6): GET /{task_id} — fetch AND check ownership in one query:
#   .filter(Task.id == task_id, Task.owner_id == current_user.id)
#   -> 404 if not found (404, not 403: don't reveal that the task exists)

# TODO(Day 6): PUT /{task_id} — partial update via TaskUpdate schema:
#   for k, v in task_in.model_dump(exclude_unset=True).items(): setattr(task, k, v)

# TODO(Day 6): DELETE /{task_id} — 204, ownership-checked

# TODO(Day 5): background task on POST — "send welcome/notification email"
#   (just print) via BackgroundTasks.add_task(), without blocking the response.
