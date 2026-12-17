from fastapi import APIRouter

from app.schemas import QuizQuestion, QuizRequest, QuizResponse

router = APIRouter()


@router.post("/quiz", response_model=QuizResponse, tags=["Quiz"])
def create_quiz(request: QuizRequest):
    # Placeholder logic: later, replace this loop with a real AI call.
    questions = []
    for i in range(1, request.num_questions + 1):
        questions.append(
            QuizQuestion(
                id=i,
                question=f"Sample question {i} about {request.topic}?",
                options=["Option A", "Option B", "Option C", "Option D"],
                correct_answer="Option A",
            )
        )

    return QuizResponse(
        topic=request.topic,
        total_questions=len(questions),
        questions=questions,
    )