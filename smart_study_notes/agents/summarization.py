from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from smart_study_notes.schemas import StudyMode
from smart_study_notes.services.llm import get_chat_model


def _instructions(mode: StudyMode) -> str:
    if mode is StudyMode.quick:
        return (
            "Produce a compact summary: 3–6 bullet points capturing only the essentials. "
            "Keep each bullet one line."
        )
    if mode is StudyMode.exam:
        return (
            "Produce an exam-oriented summary: clear sections (Key concepts, Definitions, "
            "Formulas & facts, Common pitfalls). Use bullets and bold labels where helpful."
        )
    return (
        "Produce a learning-focused summary: main ideas, how they connect, and 2–3 "
        "'why it matters' lines. Use short sections with bullets."
    )


class SummarizationAgent:
    def __init__(self, temperature: float = 0.35) -> None:
        self._llm = get_chat_model(temperature=temperature)
        self._base = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "You summarize study notes clearly and faithfully. "
                    "Do not invent facts. {extra}",
                ),
                ("human", "{notes}"),
            ]
        )

    def run(self, notes: str, mode: StudyMode) -> str:
        chain = self._base | self._llm | StrOutputParser()
        return chain.invoke({"notes": notes, "extra": _instructions(mode)}).strip()
