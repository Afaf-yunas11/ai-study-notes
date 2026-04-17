from functools import lru_cache

from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

load_dotenv()


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=(".env",),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    groq_api_key: str = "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"
    groq_model: str = "llama-3.3-70b-versatile"
    api_title: str = "Smart Study Notes Assistant"
    api_version: str = "0.1.0"


@lru_cache
def get_settings() -> Settings:
    return Settings()
