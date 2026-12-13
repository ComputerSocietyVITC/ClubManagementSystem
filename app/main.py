"""Application entry point."""

from __future__ import annotations

import logging
from contextlib import asynccontextmanager
from typing import TYPE_CHECKING

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.logging import configure_logging
from app.db.init_db import init_db

if TYPE_CHECKING:
    from collections.abc import AsyncGenerator

configure_logging()
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncGenerator[None]:
    """Manage application startup and shutdown."""
    if settings.AUTO_CREATE_TABLES:
        logger.info("AUTO_CREATE_TABLES is enabled; creating tables and seeding roles")
        init_db()

    logger.info(
        "%s v%s starting in %s mode",
        settings.PROJECT_NAME,
        settings.VERSION,
        settings.APP_ENV,
    )
    yield
    logger.info("Shutting down %s", settings.PROJECT_NAME)


app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="Backend for managing club members, events, registrations and attendance.",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=settings.cors_origins != ["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["health"])
def root() -> dict[str, str]:
    """Return a basic liveness response."""
    return {"status": "ok", "message": "Server is up and running!"}


@app.get("/health", tags=["health"])
def health() -> dict[str, str]:
    """Return service health information."""
    return {
        "status": "ok",
        "environment": settings.APP_ENV,
        "version": settings.VERSION,
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",  # noqa: S104
        port=settings.PORT,
        reload=settings.DEBUG,
    )
