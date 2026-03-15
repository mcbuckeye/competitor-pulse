from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Competitor Pulse"
    database_url: str = "postgresql://postgres:postgres@competitorpulse-postgres:5432/competitorpulse"
    cors_origins: str = "*"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
