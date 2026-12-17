from fastapi import APIRouter

from app.schemas import ChatRequest, ChatResponse

router = APIRouter()


@router.post("/chat", response_model=ChatResponse, tags=["Chat"])
def chat(request: ChatRequest):
    # Placeholder logic: later, replace this line with a real AI call.
    answer = f"You said: {request.message}"
    return ChatResponse(answer=answer)