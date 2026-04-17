from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from smart_study_notes.schemas import StudyMode
from smart_study_notes.services.llm import get_chat_model


def _level(mode: StudyMode) -> str:
    if mode is StudyMode.quick:
        return (
            "Give a brief plain-language pass: one short paragraph plus 3 bullets "
            "clarifying jargon. Keep it fast to read."
        )
    if mode is StudyMode.exam:
        return (
            "Focus on precise definitions and distinctions examiners like. "
            "Use crisp bullets; avoid unnecessary storytelling."
        )
    return (
        "Explain as if teaching a curious beginner: intuition first, then terminology, "
        "then a tiny worked example or analogy if it helps. Use headings and bullets."
    )


class SimplificationAgent:
    def __init__(self, temperature: float = 0.45) -> None:
        self._llm = get_chat_model(temperature=temperature)
        self._chain = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "You simplify complex notes while staying accurate. "
                    "Do not add new claims. {level}",
                ),
                ("human", "Based on these notes:\n\n{notes}"),
            ]
        ) | self._llm | StrOutputParser()

    def run(self, notes: str, mode: StudyMode) -> str:
        return self._chain.invoke({"notes": notes, "level": _level(mode)}).strip()
