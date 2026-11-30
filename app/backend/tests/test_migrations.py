from pathlib import Path

from alembic import command
from alembic.config import Config
from sqlalchemy import create_engine, inspect

BACKEND_DIR = Path(__file__).resolve().parents[1]


def alembic_config(database_url: str) -> Config:
    config = Config(str(BACKEND_DIR / "alembic.ini"))
    config.set_main_option("script_location", str(BACKEND_DIR / "migrations"))
    config.set_main_option("sqlalchemy.url", database_url)
    return config


def test_alembic_upgrade_head_creates_current_schema(tmp_path):
    database_url = f"sqlite:///{tmp_path / 'migration.db'}"

    command.upgrade(alembic_config(database_url), "head")

    engine = create_engine(database_url)
    tables = set(inspect(engine).get_table_names())
    assert {
        "alembic_version",
        "datasets",
        "analyses",
        "students",
        "dataset_students",
    } <= tables

    with engine.connect() as connection:
        version = connection.exec_driver_sql(
            "SELECT version_num FROM alembic_version"
        ).scalar()
    assert version == "0003_students"


def test_alembic_downgrade_returns_to_baseline(tmp_path):
    database_url = f"sqlite:///{tmp_path / 'downgrade.db'}"

    command.upgrade(alembic_config(database_url), "head")
    command.downgrade(alembic_config(database_url), "0001_baseline")

    engine = create_engine(database_url)
    assert "datasets" not in inspect(engine).get_table_names()
