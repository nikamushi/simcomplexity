"""Dataset request and response schemas."""

from __future__ import annotations

from datetime import datetime

from pydantic import field_validator
from sqlmodel import SQLModel


class DatasetCreate(SQLModel):
    name: str
    description: str | None = None

    @field_validator("name")
    @classmethod
    def name_must_not_be_blank(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Nama dataset wajib diisi.")
        if len(cleaned) > 200:
            raise ValueError("Nama dataset maksimal 200 karakter.")
        return cleaned

    @field_validator("description")
    @classmethod
    def normalize_description(cls, value: str | None) -> str | None:
        if value is None:
            return None
        cleaned = value.strip()
        return cleaned or None


class DatasetRead(SQLModel):
    id: str
    name: str
    description: str | None
    file_count: int
    student_count: int
    created_at: datetime
    updated_at: datetime
