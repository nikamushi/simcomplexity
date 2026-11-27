"""Baseline revision.

The initial schema (datasets, students, dataset_students, analyses) is added by
the next ticket. This revision only establishes the Alembic version chain so
later migrations have a stable parent.
"""

from __future__ import annotations

from collections.abc import Sequence

revision: str = "0001_baseline"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
