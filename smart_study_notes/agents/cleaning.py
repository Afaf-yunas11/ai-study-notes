from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from smart_study_notes.services.llm import get_chat_model

_SYSTEM = """You are a meticulous note editor. Your job is to clean raw notes without changing meaning.
- Fix spelling and grammar; normalize headings and bullet structure where obvious.
- Remove filler words and duplicate lines; merge fragmented sentences.
- Preserve technical terms, names, numbers, and formulas exactly.
- Output only the cleaned notes, no preamble."""


class CleaningAgent:
    def __init__(self, temperature: float = 0.1) -> None:
        self._llm = get_chat_model(temperature=temperature)
        self._chain = (
            ChatPromptTemplate.from_messages(
                [
                    ("system", _SYSTEM),
                    ("human", "{notes}"),
                ]
            )
            | self._llm
            | StrOutputParser()
        )

    def run(self, notes: str) -> str:
        return self._chain.invoke({"notes": notes}).strip()
