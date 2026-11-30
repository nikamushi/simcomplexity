"""SQLite engine and session management."""

from __future__ import annotations

from collections.abc import Iterator

from sqlalchemy import event
from sqlmodel import Session, create_engine

from app.core.config import settings


def create_db_engine(database_url: str | None = None):
    """Create an engine that enforces foreign keys on every connection."""
    engine = create_engine(
        database_url or settings.database_url,
        connect_args={"check_same_thread": False, "timeout": 30},
    )

    @event.listens_for(engine, "connect")
    def _configure_sqlite(dbapi_connection, _connection_record) -> None:
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys = ON")
        cursor.execute("PRAGMA busy_timeout = 30000")
        cursor.close()

    return engine


engine = create_db_engine()


def get_session() -> Iterator[Session]:
    with Session(engine) as session:
        yield session
