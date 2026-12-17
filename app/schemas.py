from pydantic import BaseModel, ConfigDict, Field
from typing import List

from pydantic import BaseModel, ConfigDict, Field

class HealthResponse(BaseModel):
    status: str
    version: str
    timestamp: str

class ChatRequest(BaseModel):
    # trims spaces, so "   " becomes "" and gets rejected
    model_config = ConfigDict(str_strip_whitespace=True)

    message: str = Field(
        ...,
        min_length=1,
        max_length=500,
        description="What the user wants to say to the assistant.",
        examples=["What is photosynthesis?"],
    )


class ChatResponse(BaseModel):
    answer: str


class QuizRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    topic: str = Field(
        ...,
        min_length=2,
        max_length=100,
        description="The subject the quiz should be about.",
        examples=["Photosynthesis"],
    )
    num_questions: int = Field(
        ...,
        ge=1,
        le=10,
        description="How many questions to generate (1 to 10).",
        examples=[3],
    )


class QuizQuestion(BaseModel):
    id: int
    question: str
    options: List[str]
    correct_answer: str


class QuizResponse(BaseModel):
    topic: str
    total_questions: int
    questions: List[QuizQuestion]


class SummariseRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    text: str = Field(
        ...,
        min_length=20,
        max_length=5000,
        description="The text to summarise (20 to 5000 characters).",
        examples=[
            "Photosynthesis is the process plants use to turn sunlight, water and carbon dioxide into glucose and oxygen."
        ],
    )
    max_bullets: int = Field(
        ...,
        ge=1,
        le=10,
        description="Maximum number of bullet points in the summary (1 to 10).",
        examples=[3],
    )


class SummariseResponse(BaseModel):
    summary: List[str]
    bullet_count: int
    original_length: int