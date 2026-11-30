from __future__ import annotations

from sqlmodel import Session, col, select

from app.models.student import DatasetStudent


class StudentNotFoundError(Exception):
    pass


class StudentService:
    def __init__(self, session: Session) -> None:
        self.session = session

    def list(
        self,
        dataset_id: str,
        search: str | None = None,
        tipe: str | None = None,
        completeness: str | None = None,
        sort: str = "nim",
        page: int = 1,
        page_size: int = 20,
    ) -> tuple[list[DatasetStudent], int]:
        statement = select(DatasetStudent).where(
            DatasetStudent.dataset_id == dataset_id
        )

        if search:
            statement = statement.where(col(DatasetStudent.nim).contains(search.strip()))
        if tipe in {"A1", "A2"}:
            statement = statement.where(DatasetStudent.tipe == tipe)

        if completeness == "complete":
            statement = statement.where(
                DatasetStudent.q1_available.is_(True),
                DatasetStudent.q2_available.is_(True),
                DatasetStudent.q3_available.is_(True),
            )
        elif completeness == "incomplete":
            statement = statement.where(
                (
                    DatasetStudent.q1_available.is_(False)
                    | DatasetStudent.q2_available.is_(False)
                    | DatasetStudent.q3_available.is_(False)
                )
            )

        count_statement = statement
        total = len(self.session.exec(count_statement).all())

        sort_column = {
            "nim": DatasetStudent.nim,
            "tipe": DatasetStudent.tipe,
            "created_at": DatasetStudent.created_at,
        }.get(sort, DatasetStudent.nim)
        statement = statement.order_by(sort_column.asc())
        statement = statement.offset((page - 1) * page_size).limit(page_size)

        return list(self.session.exec(statement).all()), total

    def get(self, dataset_id: str, student_id: str) -> DatasetStudent:
        membership = self.session.exec(
            select(DatasetStudent).where(
                DatasetStudent.dataset_id == dataset_id,
                DatasetStudent.id == student_id,
            )
        ).first()
        if membership is None:
            raise StudentNotFoundError("Mahasiswa tidak ditemukan pada dataset ini.")
        return membership
