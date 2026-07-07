"""
DAY 3 — CRUD routes for users (built here or in main.py first, then moved).
DAY 4 — /me and admin-guarded delete.
DAY 5 — registered in main.py with prefix="/users", tags=["users"].
"""

# TODO(Day 3): router = APIRouter()

# TODO(Day 3): POST /            — create user (db.add, db.commit, db.refresh!)
#   response_model=UserRead. Forgetting db.refresh() = returned id is None (classic trap).

# TODO(Day 3): GET /{user_id}    — 404 via HTTPException if not found:
#   user = db.query(User).filter(User.id == user_id).first()

# TODO(Day 3): GET /             — list with skip/limit applied to the QUERY:
#   db.query(User).offset(skip).limit(limit).all()
#   (same logic as drills/day1_pagination_validation.py, now done by the DB)

# TODO(Day 3): DELETE /{user_id} — status_code=204, return None

# TODO(Day 3): GET /{user_id}/posts (or /tasks) — via the relationship

# TODO(Day 4): GET /me — Depends(get_current_user); protected route
# TODO(Day 4): apply require_admin to DELETE /{user_id} — 403 for non-admins
