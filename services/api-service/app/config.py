"""
Application configuration module.

Responsibilities:
- Load environment variables
- Centralize all platform configuration
- Provide typed settings using Pydantic
- Support .env file loading
"""

from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict
import os


class Settings(BaseSettings):

    # ----------------------------------
    # Pydantic Config
    # ----------------------------------

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True
    )

    # ----------------------------------
    # App Settings
    # ----------------------------------

    APP_NAME: str = "GenAI Platform API"
    APP_VERSION: str = "0.1.0"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True

    # ----------------------------------
    # OpenAI
    # ----------------------------------

    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL: str = "gpt-4o-mini"

    MODEL_GATEWAY_URL: str = "http://model-gateway:8000"

    # ----------------------------------
    # PostgreSQL
    # ----------------------------------

    POSTGRES_HOST: str = "postgres"
    POSTGRES_PORT: int = 5432
    POSTGRES_DB: str = "genai-platform"
    POSTGRES_USER: str = "genai"
    POSTGRES_PASSWORD: str = "genai"

    # ----------------------------------
    # Neo4j
    # ----------------------------------

    NEO4J_URI: str = "neo4j://127.0.0.1:7687"
    NEO4J_USER: str = "neo4j"
    NEO4J_PASSWORD: str = "atos$123"
    NEO4J_DATABASE: str = "genai_platform"



    # ----------------------------------
    # RabbitMQ
    # ----------------------------------

    RABBITMQ_HOST: str = "rabbitmq"
    RABBITMQ_PORT: int = 5672
    RABBITMQ_USER: str = "guest"
    RABBITMQ_PASSWORD: str = "guest"

    # ----------------------------------
    # Qdrant
    # ----------------------------------

    QDRANT_HOST: str = "qdrant"
    QDRANT_PORT: int = 6333


# --------------------------------------------------
# Cached settings instance
# --------------------------------------------------

@lru_cache()
def get_settings():
    return Settings()