from fastapi import APIRouter

from app.api.routes import analyses, backups, datasets, health

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(datasets.router)
api_router.include_router(analyses.router)
api_router.include_router(backups.router)
