from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/health", tags=["Health"])

@router.get("/status")
async def status():
    return {"status": "operational"}
