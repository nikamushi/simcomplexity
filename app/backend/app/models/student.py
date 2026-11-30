"""Student identity and dataset membership tables."""

from __future__ import annotations

from datetime import datetime

from sqlmodel import Field, SQLModel, UniqueConstraint

from app.models.dataset import new_uuid, utc_now


class Student(SQLModel, table=True):
    __tablename__ = "students"

    id: str = Field(default_factory=new_uuid, primary_key=True)
    nim: str = Field(min_length=1)
    created_at: datetime = Field(default_factory=utc_now)
    updated_at: datetime = Field(default_factory=utc_now)


class DatasetStudent(SQLModel, table=True):
    __tablename__ = "dataset_students"
    __table_args__ = (
        UniqueConstraint("dataset_id", "nim", "tipe", name="uq_dataset_nim_tipe"),
    )

    id: str = Field(default_factory=new_uuid, primary_key=True)
    dataset_id: str = Field(
        foreign_key="datasets.id",
        ondelete="CASCADE",
        index=True,
    )
    student_id: str = Field(foreign_key="students.id", ondelete="RESTRICT", index=True)
    nim: str
    tipe: str
    q1_available: bool = Field(default=False)
    q2_available: bool = Field(default=False)
    q3_available: bool = Field(default=False)
    source_filename: str | None = Field(default=None)
    answers_json: str = Field(default="{}")
    created_at: datetime = Field(default_factory=utc_now)
