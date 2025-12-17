from pydantic_settings import BaseSettings
import os

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./account_management.db"
    APP_NAME: str = "Account Management Service"
    SERVICE_NAME: str = "account_management_service"
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO").upper()
    LOG_DIR: str = "logs"

    class Config:
        env_file=".env"

settings = Settings()