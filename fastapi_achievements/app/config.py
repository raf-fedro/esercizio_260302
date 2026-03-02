"""
Application settings and configuration
"""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from .env file"""
    
    # App Configuration
    APP_NAME: str = "Player Achievements REST API"
    APP_VERSION: str = "1.0.0"
    APP_DESCRIPTION: str = "REST API for managing player achievements using FastAPI and MongoDB with automatic documentation (Swagger UI and ReDoc)"
    DEBUG: bool = True
    
    # MongoDB Configuration
    MONGODB_URL: str = "mongodb://localhost:27017"
    DATABASE_NAME: str = "achievements_db"
    
    class Config:
        env_file = ".env"
        env_file_encoding = 'utf-8'


settings = Settings()
