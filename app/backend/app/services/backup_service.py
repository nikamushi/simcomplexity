from __future__ import annotations

import io
import json
import shutil
import sqlite3
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from sqlmodel import Session, select

from app.core.config import settings
from app.models.analysis import Analysis


class BackupError(Exception):
    pass


class ActiveAnalysisError(BackupError):
    pass


class InvalidBackupError(BackupError):
    pass


class BackupService:
    def __init__(self, session: Session, storage_dir: Path | None = None) -> None:
        self.session = session
        self.storage_dir = storage_dir or settings.storage_dir

    def create(self) -> dict:
        backup_id = str(uuid4())
        backups_dir = self.storage_dir / "backups"
        backups_dir.mkdir(parents=True, exist_ok=True)
        filename = f"simcomplexity-{datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')}-{backup_id}.zip"
        target = backups_dir / filename

        database_path = self._database_path()
        database_path.parent.mkdir(parents=True, exist_ok=True)

        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
            metadata = {
                "backup_id": backup_id,
                "app_version": settings.app_version,
                "created_at": datetime.now(timezone.utc).isoformat(),
                "database": "database/simcomplexity.db",
            }
            archive.writestr("metadata.json", json.dumps(metadata, ensure_ascii=False, indent=2))

            if database_path.exists():
                archive.write(database_path, "database/simcomplexity.db")

            analyses_dir = self.storage_dir / "analyses"
            if analyses_dir.exists():
                for path in analyses_dir.rglob("*"):
                    if path.is_file():
                        archive.write(path, (Path("storage") / path.relative_to(self.storage_dir)).as_posix())

        return {
            "id": backup_id,
            "filename": filename,
            "created_at": metadata["created_at"],
            "size_bytes": target.stat().st_size,
        }

    def list(self) -> list[dict]:
        backups_dir = self.storage_dir / "backups"
        backups_dir.mkdir(parents=True, exist_ok=True)
        items = []
        for path in sorted(backups_dir.glob("*.zip"), reverse=True):
            items.append({
                "id": path.stem,
                "filename": path.name,
                "created_at": datetime.fromtimestamp(path.stat().st_mtime, tz=timezone.utc).isoformat(),
                "size_bytes": path.stat().st_size,
            })
        return items

    def path_for(self, backup_id: str) -> Path:
        backups_dir = (self.storage_dir / "backups").resolve()
        matches = [
            path
            for path in backups_dir.glob("*.zip")
            if backup_id in path.stem or path.stem == backup_id
        ]
        if len(matches) != 1:
            raise BackupError("Backup tidak ditemukan.")
        path = matches[0].resolve()
        if not path.is_relative_to(backups_dir):
            raise BackupError("Path backup tidak valid.")
        return path

    def restore_upload(self, data: bytes) -> dict:
        active = self.session.exec(
            select(Analysis).where(Analysis.status.in_(["pending", "processing"]))
        ).first()
        if active is not None:
            raise ActiveAnalysisError("Restore ditolak: ada analisis pending atau processing.")

        temp_dir = self.storage_dir / "temp" / f"restore-{uuid4()}"
        temp_dir.mkdir(parents=True, exist_ok=True)

        try:
            with zipfile.ZipFile(io.BytesIO(data)) as archive:
                for member in archive.namelist():
                    if member.startswith("/") or ".." in Path(member).parts:
                        raise InvalidBackupError("Arsip mengandung path traversal.")

                required = {"metadata.json", "database/simcomplexity.db"}
                if not required.issubset(set(archive.namelist())):
                    raise InvalidBackupError("Struktur arsip backup tidak lengkap.")

                metadata = json.loads(archive.read("metadata.json"))
                if not isinstance(metadata, dict) or not metadata.get("app_version"):
                    raise InvalidBackupError("Metadata backup tidak valid.")

                archive.extractall(temp_dir)

            restored_db = temp_dir / "database" / "simcomplexity.db"
            try:
                connection = sqlite3.connect(restored_db)
                connection.execute("PRAGMA integrity_check")
                connection.execute("SELECT name FROM sqlite_master LIMIT 1")
                connection.close()
            except sqlite3.Error as error:
                raise InvalidBackupError("Database SQLite dalam arsip tidak valid.") from error

            if not restored_db.is_file():
                raise InvalidBackupError("Database backup tidak ditemukan.")

            database_path = self._database_path()
            database_path.parent.mkdir(parents=True, exist_ok=True)
            current_backup = database_path.with_suffix(".restore-safety.db")
            if database_path.exists():
                shutil.copy2(database_path, current_backup)

            shutil.copy2(restored_db, database_path)

            restored_storage = temp_dir / "storage"
            if restored_storage.exists():
                analyses_dir = self.storage_dir / "analyses"
                safety = self.storage_dir / "analyses.restore-safety"
                if analyses_dir.exists():
                    if safety.exists():
                        shutil.rmtree(safety)
                    shutil.copytree(analyses_dir, safety)
                    shutil.rmtree(analyses_dir)
                shutil.copytree(restored_storage / "analyses", analyses_dir, dirs_exist_ok=True)

            return {"restored": True, "app_version": metadata["app_version"]}
        finally:
            shutil.rmtree(temp_dir, ignore_errors=True)

    def _database_path(self) -> Path:
        prefix = "sqlite:///"
        url = settings.database_url
        if not url.startswith(prefix):
            raise BackupError("Database restore hanya mendukung SQLite lokal.")
        raw = url[len(prefix):]
        if raw.startswith("/"):
            return Path(raw)
        return Path(raw)
