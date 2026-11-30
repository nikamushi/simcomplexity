from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, UploadFile, status
from fastapi.responses import FileResponse
from sqlmodel import Session

from app.core.config import settings
from app.core.database import get_session
from app.services.backup_service import ActiveAnalysisError, BackupError, BackupService, InvalidBackupError

router = APIRouter(prefix="/backups", tags=["backups"])


def get_service(session: Session = Depends(get_session)) -> BackupService:
    return BackupService(session, settings.storage_dir)


@router.post("", status_code=status.HTTP_201_CREATED)
def create_backup(service: BackupService = Depends(get_service)) -> dict:
    return service.create()


@router.get("")
def list_backups(service: BackupService = Depends(get_service)) -> list[dict]:
    return service.list()


@router.get("/{backup_id}/download")
def download_backup(backup_id: str, service: BackupService = Depends(get_service)) -> FileResponse:
    try:
        path = service.path_for(backup_id)
    except BackupError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error
    return FileResponse(path, media_type="application/zip", filename=path.name)


@router.post("/restore")
async def restore_backup(file: UploadFile, service: BackupService = Depends(get_service)) -> dict:
    if not (file.filename or "").lower().endswith(".zip"):
        raise HTTPException(status_code=400, detail="File restore harus berformat ZIP.")
    data = await file.read()
    try:
        return service.restore_upload(data)
    except ActiveAnalysisError as error:
        raise HTTPException(status_code=409, detail=str(error)) from error
    except InvalidBackupError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
    except BackupError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
