from pydantic_settings import BaseSettings

# конфиг под sqlite


class Settings(BaseSettings):
    app_host: str = "0.0.0.0"
    app_port: int = 8000
    base_url: str = "http://localhost:8000"

    database_url: str = "sqlite:///./shortener.db"

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()
