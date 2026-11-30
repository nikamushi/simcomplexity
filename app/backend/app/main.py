from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlmodel import Session, select

from app.api.router import api_router
from app.core.config import settings
from app.core.database import engine
from app.models.analysis import Analysis


@asynccontextmanager
async def lifespan(_app: FastAPI):
    with Session(engine) as session:
        stale = list(
            session.exec(
                select(Analysis).where(Analysis.status.in_(["pending", "processing"]))
            ).all()
        )
        for analysis in stale:
            analysis.status = "failed"
            analysis.progress = 0
            analysis.current_stage = "Terputus saat restart"
            analysis.error_message = "Proses analisis terputus karena aplikasi dimulai ulang."
            session.add(analysis)
        session.commit()
    yield


app = FastAPI(
    title="SimComplexity API",
    version=settings.app_version,
    description=(
        "Local-only API for exploring notebook answer similarity. "
        "Similarity is descriptive text similarity, not proof of plagiarism."
    ),
    lifespan=lifespan,
)
app.include_router(api_router, prefix="/api")


@app.get("/", include_in_schema=False)
def root() -> dict[str, str]:
    return {
        "name": "SimComplexity API",
        "version": settings.app_version,
        "docs": "/docs",
        "health": "/api/health",
    }
