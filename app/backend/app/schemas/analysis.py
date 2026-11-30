from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel


class AnalysisRead(BaseModel):
    id: str
    dataset_id: str | None
    dataset_name_snapshot: str
    status: str
    progress: int
    current_stage: str | None
    file_count_snapshot: int
    student_count_snapshot: int
    result_path: str | None
    created_at: datetime
    started_at: datetime | None
    completed_at: datetime | None


class PairRead(BaseModel):
    pair_id: str
    nim_left: str
    nim_right: str
    similarity: float
    rank: int


class GroupSummary(BaseModel):
    group: str
    documents: int
    count: int
    minimum: float | None
    maximum: float | None
    average: float | None
    median: float | None
    standard_deviation: float | None
