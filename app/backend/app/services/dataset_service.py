"""Dataset CRUD rules."""

from __future__ import annotations

from sqlmodel import Session, col, select

from app.core.exceptions import DatasetNotFoundError
from app.models.dataset import Dataset, utc_now
from app.schemas.dataset import DatasetCreate


class DatasetService:
    def __init__(self, session: Session) -> None:
        self.session = session

    def list(self) -> list[Dataset]:
        statement = select(Dataset).order_by(col(Dataset.created_at).desc())
        return list(self.session.exec(statement))

    def get(self, dataset_id: str) -> Dataset:
        dataset = self.session.get(Dataset, dataset_id)
        if dataset is None:
            raise DatasetNotFoundError(dataset_id)
        return dataset

    def create(self, payload: DatasetCreate) -> Dataset:
        dataset = Dataset(name=payload.name, description=payload.description)
        self.session.add(dataset)
        self.session.commit()
        self.session.refresh(dataset)
        return dataset

    def delete(self, dataset_id: str) -> None:
        """Delete the dataset.

        Membership rows cascade; analysis history is kept with its dataset
        reference nulled by the database.
        """
        dataset = self.get(dataset_id)
        self.session.delete(dataset)
        self.session.commit()

    def touch(self, dataset: Dataset) -> Dataset:
        """Refresh ``updated_at`` after counts change."""
        dataset.updated_at = utc_now()
        self.session.add(dataset)
        self.session.commit()
        self.session.refresh(dataset)
        return dataset
