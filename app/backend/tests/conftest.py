import os
import sys
import tempfile
from pathlib import Path

import pytest

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

# Must happen before app.core.config is imported by any test module.
_TEST_DATABASE_DIR = Path(tempfile.mkdtemp(prefix="simcomplexity-tests-"))
os.environ["SIMCOMPLEXITY_DATABASE_URL"] = (
    f"sqlite:///{_TEST_DATABASE_DIR / 'simcomplexity-test.db'}"
)


@pytest.fixture(scope="session", autouse=True)
def migrated_database():
    """Apply the real migrations once so tests exercise the shipped schema."""
    from alembic import command
    from alembic.config import Config

    config = Config(str(BACKEND_DIR / "alembic.ini"))
    config.set_main_option("script_location", str(BACKEND_DIR / "migrations"))
    config.set_main_option("sqlalchemy.url", os.environ["SIMCOMPLEXITY_DATABASE_URL"])
    command.upgrade(config, "head")
    yield


@pytest.fixture()
def client(migrated_database):
    from fastapi.testclient import TestClient

    from app.main import app

    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture(autouse=True)
def clean_database(migrated_database):
    """Keep each test isolated without recreating the schema."""
    from sqlalchemy import text

    from app.core.database import engine

    yield

    with engine.begin() as connection:
        connection.execute(text("DELETE FROM dataset_students"))
        connection.execute(text("DELETE FROM students"))
        connection.execute(text("DELETE FROM analyses"))
        connection.execute(text("DELETE FROM datasets"))
