from functools import lru_cache

from langchain_groq import ChatGroq

from smart_study_notes.config import get_settings


@lru_cache
def get_chat_model(temperature: float = 0.3) -> ChatGroq:
    s = get_settings()
    return ChatGroq(
        model=s.groq_model,
        groq_api_key=s.groq_api_key,
        temperature=temperature,
    )
