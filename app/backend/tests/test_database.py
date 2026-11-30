from sqlalchemy.exc import IntegrityError

from app.core.database import create_db_engine


def test_foreign_keys_are_enabled_on_every_connection(tmp_path):
    engine = create_db_engine(f"sqlite:///{tmp_path / 'fk.db'}")

    with engine.connect() as connection:
        assert connection.exec_driver_sql("PRAGMA foreign_keys").scalar() == 1

    with engine.connect() as connection:
        assert connection.exec_driver_sql("PRAGMA foreign_keys").scalar() == 1


def test_foreign_key_violation_is_rejected(tmp_path):
    engine = create_db_engine(f"sqlite:///{tmp_path / 'fk-enforced.db'}")

    with engine.begin() as connection:
        connection.exec_driver_sql("CREATE TABLE parent (id TEXT PRIMARY KEY)")
        connection.exec_driver_sql(
            "CREATE TABLE child ("
            "id TEXT PRIMARY KEY, "
            "parent_id TEXT NOT NULL REFERENCES parent(id)"
            ")"
        )

    try:
        with engine.begin() as connection:
            connection.exec_driver_sql(
                "INSERT INTO child (id, parent_id) VALUES ('c1', 'missing')"
            )
    except IntegrityError:
        pass
    else:
        raise AssertionError("SQLite accepted an orphan foreign key row")
