from langchain_core.messages import HumanMessage
from pydantic import BaseModel, Field

from smart_study_notes.schemas import QuizItem, StudyMode
from smart_study_notes.services.llm import get_chat_model


class _QuizOut(BaseModel):
    items: list[QuizItem] = Field(default_factory=list)


def _count(mode: StudyMode) -> int:
    if mode is StudyMode.quick:
        return 3
    if mode is StudyMode.exam:
        return 10
    return 6


def _style(mode: StudyMode) -> str:
    if mode is StudyMode.quick:
        return "Short stems; focus on recall of main ideas."
    if mode is StudyMode.exam:
        return "Exam-style: tricky distractors, precise wording, test common confusions."
    return "Pedagogical: one question checks intuition; explanations teach."


class QuizAgent:
    def __init__(self, temperature: float = 0.4) -> None:
        self._llm = get_chat_model(temperature=temperature)

    def run(self, notes: str, mode: StudyMode) -> list[QuizItem]:
        n = _count(mode)
        structured = self._llm.with_structured_output(_QuizOut)
        content = (
            "Create exactly {n} multiple-choice questions from the notes below.\n"
            "Each question must have exactly 4 choices. Set correct_index 0–3.\n"
            "Explanations should be 1–3 sentences. Style: {style}\n\n"
            "NOTES:\n{notes}"
        ).format(n=n, style=_style(mode), notes=notes)
        out: _QuizOut = structured.invoke([HumanMessage(content=content)])
        return out.items[:n]
