from pydantic import BaseModel
from typing import Optional

class ClinicalQuery(BaseModel):
    patient_id: str
    question: str
    context: Optional[str] = None
    
class ClinicalResponse(BaseModel):
    answer: str
    confidence: float
    sources: list
