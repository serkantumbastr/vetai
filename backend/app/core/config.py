from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "VetMind Clinical AI"
    environment: str = Field(default="development")
    jwt_secret: str = Field(default="change-me")
    openai_model: str = Field(default="gpt-4.1")
    database_url: str = Field(default="postgresql+psycopg://vetai:vetai@localhost:5432/vetai")

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
