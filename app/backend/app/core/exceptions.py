"""Application-level exceptions shared by API and services."""

from __future__ import annotations


class NotFoundError(Exception):
    """Raised when a requested record does not exist."""


class DatasetNotFoundError(NotFoundError):
    def __init__(self, dataset_id: str) -> None:
        super().__init__(f"Dataset {dataset_id} tidak ditemukan.")
        self.dataset_id = dataset_id
