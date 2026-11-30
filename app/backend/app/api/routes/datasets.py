"""Dataset endpoints."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from sqlmodel import Session

from app.core.database import get_session
from app.core.exceptions import DatasetNotFoundError
from app.schemas.dataset import DatasetCreate, DatasetRead
from app.schemas.upload import UploadSummary
from app.schemas.student import StudentDetail, StudentPage, StudentRead, membership_to_detail
from app.services.dataset_service import DatasetService
from app.services.upload_service import UploadService
from app.services.student_service import StudentNotFoundError, StudentService

router = APIRouter(prefix="/datasets", tags=["datasets"])

SessionDep = Annotated[Session, Depends(get_session)]


def get_service(session: SessionDep) -> DatasetService:
    return DatasetService(session)


ServiceDep = Annotated[DatasetService, Depends(get_service)]


@router.get("", response_model=list[DatasetRead])
def list_datasets(service: ServiceDep) -> list[DatasetRead]:
    return [DatasetRead.model_validate(dataset) for dataset in service.list()]


@router.post("", response_model=DatasetRead, status_code=status.HTTP_201_CREATED)
def create_dataset(payload: DatasetCreate, service: ServiceDep) -> DatasetRead:
    return DatasetRead.model_validate(service.create(payload))


@router.get("/{dataset_id}", response_model=DatasetRead)
def get_dataset(dataset_id: str, service: ServiceDep) -> DatasetRead:
    try:
        return DatasetRead.model_validate(service.get(dataset_id))
    except DatasetNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error


@router.delete("/{dataset_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_dataset(dataset_id: str, service: ServiceDep) -> None:
    try:
        service.delete(dataset_id)
    except DatasetNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error


@router.get("/{dataset_id}/students", response_model=StudentPage)
def list_students(
    dataset_id: str,
    session: SessionDep,
    search: str | None = None,
    tipe: str | None = None,
    completeness: str | None = None,
    sort: str = "nim",
    page: int = 1,
    page_size: int = 20,
) -> StudentPage:
    if page < 1 or page_size < 1 or page_size > 100:
        raise HTTPException(status_code=422, detail="Parameter pagination tidak valid.")

    try:
        DatasetService(session).get(dataset_id)
    except DatasetNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error

    items, total = StudentService(session).list(
        dataset_id=dataset_id,
        search=search,
        tipe=tipe,
        completeness=completeness,
        sort=sort,
        page=page,
        page_size=page_size,
    )
    return StudentPage(
        items=[
            StudentRead(
                id=item.id,
                nim=item.nim,
                tipe=item.tipe,
                q1_available=item.q1_available,
                q2_available=item.q2_available,
                q3_available=item.q3_available,
                source_filename=item.source_filename,
                created_at=item.created_at,
            )
            for item in items
        ],
        total=total,
        page=page,
        page_size=page_size,
    )


@router.get("/{dataset_id}/students/{student_id}", response_model=StudentDetail)
def get_student(dataset_id: str, student_id: str, session: SessionDep) -> StudentDetail:
    try:
        DatasetService(session).get(dataset_id)
        membership = StudentService(session).get(dataset_id, student_id)
        return membership_to_detail(membership)
    except DatasetNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error
    except StudentNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error


@router.post("/{dataset_id}/upload", response_model=UploadSummary)
async def upload_notebooks(
    dataset_id: str,
    session: SessionDep,
    files: Annotated[list[UploadFile], File(description="Notebook .ipynb")],
) -> UploadSummary:
    uploads = [(file.filename or "notebook.ipynb", await file.read()) for file in files]

    try:
        return UploadService(session).process(dataset_id, uploads)
    except DatasetNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error
