from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"
    provider_timeout_seconds: float = 30.0
    max_upload_bytes: int = 5 * 1024 * 1024

settings = Settings()
