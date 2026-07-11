"""Day 3 - SQLAlchemy plumbing."""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine("sqlite:///./app.db",
                       connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    """Yield a session per request; always close it afterwards."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
