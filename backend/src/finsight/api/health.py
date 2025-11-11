"""Health check endpoints"""

from fastapi import APIRouter

from finsight.config import settings

router = APIRouter(tags=["health"])


@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "ok",
        "version": settings.api_version,
        "service": "FinSight API",
    }
