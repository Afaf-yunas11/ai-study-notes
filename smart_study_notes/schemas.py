from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class StudyMode(str, Enum):
    quick = "quick"
    exam = "exam"
    learn = "learn"


class ProcessRequest(BaseModel):
    notes: str = Field(..., min_length=1, description="Raw user notes to process")
    mode: StudyMode = Field(default=StudyMode.quick, description="Pipeline emphasis")


class QuizItem(BaseModel):
    question: str
    choices: list[str] = Field(default_factory=list)
    correct_index: int = 0
    explanation: str = ""


class StudyMaterial(BaseModel):
    cleaned_notes: str
    summary: str
    simplified: str
    quiz: list[QuizItem] = Field(default_factory=list)
    mode: StudyMode
    meta: dict[str, Any] = Field(default_factory=dict)


class ProcessResponse(BaseModel):
    success: bool = True
    material: StudyMaterial | None = None
    error: str | None = None
