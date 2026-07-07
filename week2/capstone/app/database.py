"""
DAY 3 — SQLAlchemy setup: engine, session factory, Base, get_db dependency.

Before starting, do drills/day3_fake_db.py — this module is the "real"
version of your FakeDB.
"""

# TODO(Day 3): imports
# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker, declarative_base
# from app.config import settings

# TODO(Day 3): engine — for SQLite you need connect_args:
# engine = create_engine(settings.DATABASE_URL,
#                        connect_args={"check_same_thread": False})

# TODO(Day 3): SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# TODO(Day 3): Base = declarative_base()

# TODO(Day 3): the get_db dependency. This is THE pattern of the week:
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db          # request runs here
#     finally:
#         db.close()        # always runs after the response — like teardown
#
# Usage in routes: db: Session = Depends(get_db)
