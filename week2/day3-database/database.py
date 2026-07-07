"""
Day 3 — SQLAlchemy setup. Fill the TODOs. This is the plumbing every route uses.
"""

# TODO:
# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker, declarative_base
#
# engine = create_engine("sqlite:///./app.db",
#                        connect_args={"check_same_thread": False})   # SQLite needs this
# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# Base = declarative_base()
#
# # THE pattern of the week: setup a session, hand it to the route, always close it.
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db          # the request runs while paused here
#     finally:
#         db.close()        # runs after the response is sent
