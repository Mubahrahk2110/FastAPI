import re

from fastapi import APIRouter

from app.schemas import SummariseRequest, SummariseResponse

router = APIRouter()


@router.post("/summarise", response_model=SummariseResponse, tags=["Summarise"])
def summarise(request: SummariseRequest):
    # Placeholder logic: split the text into sentences and keep the first few.
    # Later, replace this with a real AI call that returns the same shape.
    sentences = re.split(r"(?<=[.!?])\s+", request.text)
    sentences = [s.strip() for s in sentences if s.strip()]
    bullets = sentences[: request.max_bullets]

    return SummariseResponse(
        summary=bullets,
        bullet_count=len(bullets),
        original_length=len(request.text),
    )