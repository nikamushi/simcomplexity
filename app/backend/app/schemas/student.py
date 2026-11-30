from __future__ import annotations

import json
from datetime import datetime

from pydantic import BaseModel


class StudentRead(BaseModel):
    id: str
    nim: str
    tipe: str
    q1_available: bool
    q2_available: bool
    q3_available: bool
    source_filename: str | None
    created_at: datetime


class StudentDetail(StudentRead):
    q1_answer: str
    q2_answer: str
    q3_answer: str


class StudentPage(BaseModel):
    items: list[StudentRead]
    total: int
    page: int
    page_size: int


def membership_to_detail(membership) -> StudentDetail:
    answers = json.loads(membership.answers_json or "{}")
    return StudentDetail(
        id=membership.id,
        nim=membership.nim,
        tipe=membership.tipe,
        q1_available=membership.q1_available,
        q2_available=membership.q2_available,
        q3_available=membership.q3_available,
        source_filename=membership.source_filename,
        created_at=membership.created_at,
        q1_answer=answers.get("Q1", ""),
        q2_answer=answers.get("Q2", ""),
        q3_answer=answers.get("Q3", ""),
    )
