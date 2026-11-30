from fastapi import FastAPI

from app.api.router import api_router
from app.core.config import settings

app = FastAPI(
    title="SimComplexity API",
    version=settings.app_version,
    description=(
        "Local-only API for exploring notebook answer similarity. "
        "Similarity is descriptive text similarity, not proof of plagiarism."
    ),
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
