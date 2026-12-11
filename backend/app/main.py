
from fastapi import FastAPI

app = FastAPI(
    title="Distribo AI",
    description="AI-powered distribution workflow intelligence platform",
    version="0.1.0",
)


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "application": "Distribo AI",
    }
