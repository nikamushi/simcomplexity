"""Dataset endpoints."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from app.core.database import get_session
from app.core.exceptions import DatasetNotFoundError
from app.schemas.dataset import DatasetCreate, DatasetRead
from app.services.dataset_service import DatasetService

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
