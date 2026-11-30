"""Runtime configuration loaded from environment variables and .env files."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

BACKEND_DIR = Path(__file__).resolve().parents[2]
APP_DIR = BACKEND_DIR.parent
REPO_ROOT = APP_DIR.parent

load_dotenv(REPO_ROOT / ".env")
load_dotenv(BACKEND_DIR / ".env", override=False)

APP_VERSION = "0.1.0"
DEFAULT_DATABASE_URL = "sqlite:///./simcomplexity.db"
DEFAULT_STORAGE_DIR = "../storage"


def _normalize_database_url(database_url: str) -> str:
    """Resolve relative SQLite paths against the backend directory."""
    prefix = "sqlite:///"
    if not database_url.startswith(prefix):
        return database_url

    raw_path = database_url[len(prefix) :]
    if not raw_path or raw_path == ":memory:":
        return database_url

    path = Path(raw_path)
    if not path.is_absolute():
        path = (BACKEND_DIR / path).resolve()
    return f"{prefix}{path.as_posix()}"


def _resolve_storage_dir(storage_dir: str) -> Path:
    path = Path(storage_dir)
    if not path.is_absolute():
        path = (BACKEND_DIR / path).resolve()
    return path


@dataclass(frozen=True)
class Settings:
    host: str
    port: int
    database_url: str
    storage_dir: Path
    app_version: str
    max_upload_size_mb: int


def load_settings() -> Settings:
    return Settings(
        host=os.getenv("SIMCOMPLEXITY_HOST", "127.0.0.1"),
        port=int(os.getenv("SIMCOMPLEXITY_PORT", "8000")),
        database_url=_normalize_database_url(
            os.getenv("SIMCOMPLEXITY_DATABASE_URL", DEFAULT_DATABASE_URL)
        ),
        storage_dir=_resolve_storage_dir(
            os.getenv("SIMCOMPLEXITY_STORAGE_DIR", DEFAULT_STORAGE_DIR)
        ),
        app_version=APP_VERSION,
        max_upload_size_mb=int(os.getenv("SIMCOMPLEXITY_MAX_UPLOAD_MB", "50")),
    )


settings = load_settings()
