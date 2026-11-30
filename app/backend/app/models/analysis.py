"""Analysis history table.

Rows survive dataset deletion: ``dataset_id`` is nulled while the snapshot
columns keep the analysis readable.
"""

from __future__ import annotations

from datetime import datetime

from sqlmodel import Field, SQLModel

from app.models.dataset import new_uuid, utc_now


class Analysis(SQLModel, table=True):
    __tablename__ = "analyses"

    id: str = Field(default_factory=new_uuid, primary_key=True)
    dataset_id: str | None = Field(
        default=None,
        foreign_key="datasets.id",
        ondelete="SET NULL",
    )
    dataset_name_snapshot: str
    status: str = Field(default="pending")
    progress: int = Field(default=0, ge=0, le=100)
    current_stage: str | None = Field(default=None)
    file_count_snapshot: int = Field(default=0, ge=0)
    student_count_snapshot: int = Field(default=0, ge=0)
    type_distribution_snapshot: str = Field(default="{}")
    tfidf_config_snapshot: str = Field(default="{}")
    app_version: str | None = Field(default=None)
    result_path: str | None = Field(default=None)
    error_message: str | None = Field(default=None)
    created_at: datetime = Field(default_factory=utc_now)
    started_at: datetime | None = Field(default=None)
    completed_at: datetime | None = Field(default=None)
    updated_at: datetime = Field(default_factory=utc_now)
