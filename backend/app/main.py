import logging

from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.api.v1.router import router as api_v1_router
from app.core.config import settings
from app.core.logging_config import setup_logging
from app.core.exception_handlers import register_exception_handlers
from app.db.dependencies import get_db
from fastapi.middleware.cors import CORSMiddleware

setup_logging()

logger = logging.getLogger(__name__)

app = FastAPI(
    title=settings.APP_NAME,
    description="AI-powered distribution workflow intelligence platform",
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
register_exception_handlers(app)

# API versioning
app.include_router(
    api_v1_router,
    prefix="/api/v1",
)


@app.get("/health")
async def health_check():
    logger.info("Application health check requested")

    return {
        "status": "healthy",
        "application": settings.APP_NAME,
        "environment": settings.APP_ENV,
    }


@app.get("/health/database")
def database_health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))

    logger.info("Database health check successful")

    return {
        "status": "healthy",
        "database": "connected",
    }