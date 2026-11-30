import io
import json
import sqlite3
import zipfile

from app.core.config import settings


def test_create_backup_contains_database_metadata_and_storage(client):
    response = client.post("/api/backups")

    assert response.status_code == 201
    body = response.json()
    assert body["id"]
    assert body["filename"].endswith(".zip")

    download = client.get(f"/api/backups/{body['id']}/download")
    assert download.status_code == 200
    assert download.headers["content-type"].startswith("application/")

    with zipfile.ZipFile(io.BytesIO(download.content)) as archive:
        names = set(archive.namelist())
        assert "metadata.json" in names
        assert "database/simcomplexity.db" in names


def test_restore_rejects_traversal_archive(client):
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("metadata.json", json.dumps({"app_version":"0.1.0"}))
        archive.writestr("database/simcomplexity.db", b"not sqlite")
        archive.writestr("../../escape.txt", "malicious")

    response = client.post(
        "/api/backups/restore",
        files={"file": ("bad.zip", zip_buffer.getvalue(), "application/zip")},
    )

    assert response.status_code == 400


def test_restore_rejects_invalid_database(client):
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("metadata.json", json.dumps({"app_version":"0.1.0"}))
        archive.writestr("database/simcomplexity.db", b"not sqlite")

    response = client.post(
        "/api/backups/restore",
        files={"file": ("invalid.zip", zip_buffer.getvalue(), "application/zip")},
    )

    assert response.status_code == 400


def test_restore_rejects_active_processing_analysis(client):
    from sqlmodel import Session
    from app.core.database import engine
    from app.models.analysis import Analysis

    with Session(engine) as session:
        session.add(Analysis(dataset_name_snapshot="Active", status="processing", progress=40))
        session.commit()

    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("metadata.json", json.dumps({"app_version":"0.1.0"}))
        temp_db = io.BytesIO()

    response = client.post(
        "/api/backups/restore",
        files={"file": ("valid.zip", zip_buffer.getvalue(), "application/zip")},
    )

    assert response.status_code == 409
