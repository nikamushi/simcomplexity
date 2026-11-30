"""Create students and dataset_students tables.

Revision ID: 0003_students
Revises: 0002_datasets_analyses
"""

from __future__ import annotations

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0003_students"
down_revision: str | None = "0002_datasets_analyses"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "students",
        sa.Column("id", sa.Text(), primary_key=True),
        sa.Column("nim", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_students_nim", "students", ["nim"])

    op.create_table(
        "dataset_students",
        sa.Column("id", sa.Text(), primary_key=True),
        sa.Column("dataset_id", sa.Text(), nullable=False),
        sa.Column("student_id", sa.Text(), nullable=False),
        sa.Column("nim", sa.Text(), nullable=False),
        sa.Column("tipe", sa.Text(), nullable=False),
        sa.Column("q1_available", sa.Boolean(), nullable=False, server_default="0"),
        sa.Column("q2_available", sa.Boolean(), nullable=False, server_default="0"),
        sa.Column("q3_available", sa.Boolean(), nullable=False, server_default="0"),
        sa.Column("source_filename", sa.Text(), nullable=True),
        sa.Column("answers_json", sa.Text(), nullable=False, server_default="{}"),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(
            ["dataset_id"],
            ["datasets.id"],
            name="fk_dataset_students_dataset_id",
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["student_id"],
            ["students.id"],
            name="fk_dataset_students_student_id",
            ondelete="RESTRICT",
        ),
        sa.CheckConstraint("tipe IN ('A1', 'A2')", name="ck_dataset_students_tipe"),
        sa.UniqueConstraint(
            "dataset_id", "nim", "tipe", name="uq_dataset_nim_tipe"
        ),
    )
    op.create_index(
        "ix_dataset_students_dataset_id", "dataset_students", ["dataset_id"]
    )
    op.create_index(
        "ix_dataset_students_student_id", "dataset_students", ["student_id"]
    )


def downgrade() -> None:
    op.drop_table("dataset_students")
    op.drop_table("students")
