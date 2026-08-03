"""Application settings loaded from environment variables.

This module keeps configuration centralized and typed. It uses Pydantic so the
application can validate configuration at startup rather than failing later in
runtime flows.
"""

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Central settings object for the backend service."""

    app_name: str = Field(default="SupportIQ Enterprise")
    environment: str = Field(default="development")
    debug: bool = Field(default=True)
    database_url: str = Field(..., alias="DATABASE_URL")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")
    jwt_secret_key: str = Field(default="change-me-in-production", alias="JWT_SECRET_KEY")
    jwt_algorithm: str = Field(default="HS256", alias="JWT_ALGORITHM")
    jwt_access_token_expire_minutes: int = Field(default=60, alias="JWT_ACCESS_TOKEN_EXPIRE_MINUTES")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return a cached settings object for the application lifecycle."""
    return Settings()
