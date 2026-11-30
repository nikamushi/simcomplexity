"""Notebook upload: validate, extract, and persist dataset membership."""

from __future__ import annotations

import json
import shutil
import tempfile
from collections.abc import Sequence
from pathlib import Path

from sqlmodel import Session, col, func, select

from app.analysis.notebook_parser import (
    QUESTION_KEYS,
    NotebookParseError,
    parse_notebook,
)
from app.core.config import settings
from app.models.dataset import Dataset, utc_now
from app.models.student import DatasetStudent, Student
from app.schemas.dataset import DatasetRead
from app.schemas.upload import UploadIssue, UploadSummary
from app.services.dataset_service import DatasetService

AVAILABILITY_FIELDS = {
    "Q1": "q1_available",
    "Q2": "q2_available",
    "Q3": "q3_available",
}


class UploadService:
    def __init__(self, session: Session, storage_dir: Path | None = None) -> None:
        self.session = session
        self.storage_dir = storage_dir or settings.storage_dir
        self.max_bytes = settings.max_upload_size_mb * 1024 * 1024

    def process(
        self, dataset_id: str, uploads: Sequence[tuple[str, bytes]]
    ) -> UploadSummary:
        dataset = DatasetService(self.session).get(dataset_id)
        temp_root = self.storage_dir / "temp"
        temp_root.mkdir(parents=True, exist_ok=True)
        temp_dir = Path(tempfile.mkdtemp(prefix="upload-", dir=temp_root))

        issues: list[UploadIssue] = []
        accepted: list[DatasetStudent] = []
        seen: set[tuple[str, str]] = set()
        duplicates = 0
        invalid = 0

        try:
            for index, (raw_name, data) in enumerate(uploads):
                filename = Path(raw_name).name

                if not filename.lower().endswith(".ipynb"):
                    invalid += 1
                    issues.append(
                        UploadIssue(
                            filename=filename,
                            message="Hanya file .ipynb yang diterima.",
                        )
                    )
                    continue

                if len(data) > self.max_bytes:
                    invalid += 1
                    issues.append(
                        UploadIssue(
                            filename=filename,
                            message=(
                                "Ukuran file melebihi batas "
                                f"{settings.max_upload_size_mb} MB."
                            ),
                        )
                    )
                    continue

                target = temp_dir / f"{index:04d}-{filename}"
                target.write_bytes(data)

                try:
                    parsed = parse_notebook(target.read_bytes(), filename)
                except NotebookParseError as error:
                    invalid += 1
                    issues.append(
                        UploadIssue(filename=filename, message=str(error))
                    )
                    continue

                for message in parsed.issues:
                    issues.append(UploadIssue(filename=filename, message=message))

                if parsed.nim is None or parsed.tipe is None:
                    invalid += 1
                    continue

                key = (parsed.nim, parsed.tipe)
                if key in seen or self._membership_exists(dataset.id, *key):
                    duplicates += 1
                    issues.append(
                        UploadIssue(
                            filename=filename,
                            message=(
                                f"Duplikat NIM {parsed.nim} tipe {parsed.tipe}; "
                                "notebook ini dilewati."
                            ),
                        )
                    )
                    continue

                seen.add(key)
                student = self._get_or_create_student(parsed.nim)
                membership = DatasetStudent(
                    dataset_id=dataset.id,
                    student_id=student.id,
                    nim=parsed.nim,
                    tipe=parsed.tipe,
                    q1_available=bool(parsed.answers["Q1"]),
                    q2_available=bool(parsed.answers["Q2"]),
                    q3_available=bool(parsed.answers["Q3"]),
                    source_filename=filename,
                    answers_json=json.dumps(parsed.answers, ensure_ascii=False),
                )
                self.session.add(membership)
                accepted.append(membership)

            dataset.file_count += len(accepted)
            dataset.updated_at = utc_now()
            self.session.add(dataset)
            self.session.commit()
            self.session.refresh(dataset)

            dataset.student_count = self._count_students(dataset.id)
            dataset.updated_at = utc_now()
            self.session.add(dataset)
            self.session.commit()
            self.session.refresh(dataset)
        finally:
            shutil.rmtree(temp_dir, ignore_errors=True)

        return UploadSummary(
            files_received=len(uploads),
            files_accepted=len(accepted),
            students_created=len(accepted),
            duplicates=duplicates,
            invalid_files=invalid,
            type_distribution=self._type_distribution(accepted),
            completeness={
                question: sum(
                    1
                    for membership in accepted
                    if getattr(membership, AVAILABILITY_FIELDS[question])
                )
                for question in QUESTION_KEYS
            },
            issues=issues,
            dataset=DatasetRead.model_validate(dataset),
        )

    def _membership_exists(self, dataset_id: str, nim: str, tipe: str) -> bool:
        statement = select(DatasetStudent).where(
            DatasetStudent.dataset_id == dataset_id,
            DatasetStudent.nim == nim,
            DatasetStudent.tipe == tipe,
        )
        return self.session.exec(statement).first() is not None

    def _get_or_create_student(self, nim: str) -> Student:
        student = self.session.exec(select(Student).where(Student.nim == nim)).first()
        if student is not None:
            return student

        student = Student(nim=nim)
        self.session.add(student)
        self.session.flush()
        return student

    def _count_students(self, dataset_id: str) -> int:
        statement = select(func.count(func.distinct(col(DatasetStudent.nim)))).where(
            DatasetStudent.dataset_id == dataset_id
        )
        return int(self.session.exec(statement).one() or 0)

    @staticmethod
    def _type_distribution(memberships: Sequence[DatasetStudent]) -> dict[str, int]:
        distribution = {"A1": 0, "A2": 0}
        for membership in memberships:
            distribution[membership.tipe] += 1
        return distribution
