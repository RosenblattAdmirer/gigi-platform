from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="allow")

    project_name: str = "Gigi Platform API"
    environment: Literal["dev", "prod"] = "dev"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"
    gcp_project_id: str = "gcp-dev-gigi"
    firestore_default_collection: str = "chatSessions"
    storage_bucket_uploads: str = "gigi-uploads"
    storage_bucket_outputs: str = "gigi-outputs"
    vertex_agent_id: str = ""
    document_ai_processor_id: str = ""
    document_ai_location: str = "us"
    allow_origins: list[str] = ["http://localhost:5173"]


@lru_cache
def get_settings() -> Settings:
    return Settings()
