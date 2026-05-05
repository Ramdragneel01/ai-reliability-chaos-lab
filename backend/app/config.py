from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_env: str = Field(default="development", alias="APP_ENV")
    api_key: str = Field(default="", alias="API_KEY")
    rate_limit_per_minute: int = Field(default=120, alias="RATE_LIMIT_PER_MINUTE")
    max_request_bytes: int = Field(default=1_048_576, alias="MAX_REQUEST_BYTES")
    cors_origins: str = Field(default="http://localhost:5173", alias="CORS_ORIGINS")
    allowed_hosts: str = Field(default="localhost,127.0.0.1", alias="ALLOWED_HOSTS")
    default_policy_mode: str = Field(default="balanced", alias="DEFAULT_POLICY_MODE")


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
