from fastapi import APIRouter
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.core.config import settings
from app.core.database import engine

router = APIRouter(tags=["health"])


@router.get("/health")
def health() -> dict[str, str]:
    """Report backend and SQLite availability for the shell UI."""
    database = "ok"
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
            connection.execute(text("PRAGMA foreign_keys"))
    except SQLAlchemyError:
        database = "error"

    return {
        "status": "ok" if database == "ok" else "error",
        "database": database,
        "version": settings.app_version,
    }
