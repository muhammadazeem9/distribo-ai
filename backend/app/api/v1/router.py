from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
async def api_health():
    return {
        "success": True,
        "message": "Distribo AI API V1 is operational.",
        "version": "v1",
    }