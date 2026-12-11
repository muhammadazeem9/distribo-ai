
from fastapi import FastAPI
from app.core.config import settings

app = FastAPI(
    title="Distribo AI",
    description="AI-powered distribution workflow intelligence platform",
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "application": settings.APP_NAME,
        "environment": settings.APP_ENV
    }
