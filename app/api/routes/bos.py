from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class BosRequest(BaseModel):
    question: str

@router.post("/ask")
async def ask_bos(payload: BosRequest):
    return {
        "module": "BOS",
        "question": payload.question,
        "response": f"BOS received your question: {payload.question}"
    }