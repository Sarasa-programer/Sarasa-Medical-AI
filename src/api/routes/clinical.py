from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/clinical", tags=["Clinical"])

@router.post("/query")
async def clinical_query(payload: dict):
    """Process a clinical query through the RAG pipeline."""
    return {"answer": "Clinical reasoning placeholder"}
