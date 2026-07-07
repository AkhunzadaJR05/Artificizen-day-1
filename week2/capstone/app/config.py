"""
Settings loaded from .env — used from Day 3 (DATABASE_URL) and Day 4 (JWT).

Plan note: throwaway secret values only. Never commit a real .env.
"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    SECRET_KEY: str = "change-me-throwaway-dev-key"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    DATABASE_URL: str = "sqlite:///./app.db"

    class Config:
        env_file = ".env"


settings = Settings()
