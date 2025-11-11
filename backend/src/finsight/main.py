"""FastAPI application entry point"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from finsight.api import health
from finsight.config import settings

app = FastAPI(
    title="FinSight API",
    description="Financial RAG System for SEC 10-K Analysis",
    version=settings.api_version,
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(health.router)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to FinSight API",
        "version": settings.api_version,
        "docs": "/docs",
    }
