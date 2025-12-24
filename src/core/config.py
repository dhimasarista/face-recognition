from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "FastAPI Scaffold"
    API_V1_STR: str = "/api/v1"
    WEB_STR: str = ""
    DATABASE_URL: str
    POSTGRES_SERVER: str | None = None
    POSTGRES_PORT: int | None = None
    POSTGRES_USER: str | None = None
    POSTGRES_PASSWORD: str | None = None
    POSTGRES_DB: str | None = None

    class Config:
        case_sensitive = True
        env_file = ".env"

settings = Settings()
