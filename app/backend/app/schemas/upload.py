"""Upload response schemas."""

from __future__ import annotations

from pydantic import BaseModel

from app.schemas.dataset import DatasetRead


class UploadIssue(BaseModel):
    filename: str
    message: str


class UploadSummary(BaseModel):
    files_received: int
    files_accepted: int
    students_created: int
    duplicates: int
    invalid_files: int
    type_distribution: dict[str, int]
    completeness: dict[str, int]
    issues: list[UploadIssue]
    dataset: DatasetRead
