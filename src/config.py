from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional


class Settings(BaseSettings):
    PROJECT_NAME: str = "RAG Enterprise Research & Production Lab"
    VERSION: str = "2.0.0"
    ENVIRONMENT: str = "production"
    DEBUG: bool = False
    
    # API & Security
    API_PREFIX: str = "/api/v1"
    SECRET_KEY: str = "enterprise-rag-lab-secret-key-change-in-prod"
    RATE_LIMIT_PER_MINUTE: int = 100
    
    # LLM Gateway
    DEFAULT_LLM_PROVIDER: str = "openai"
    OPENAI_API_KEY: Optional[str] = "mock-openai-key"
    ANTHROPIC_API_KEY: Optional[str] = "mock-anthropic-key"
    DEFAULT_MODEL: str = "gpt-4o"
    FALLBACK_MODEL: str = "claude-3-5-sonnet"
    LOCAL_MODEL_ENDPOINT: str = "http://localhost:11434/v1"
    
    # Vector Database
    VECTOR_DB_TYPE: str = "qdrant" # qdrant, pgvector, mock
    VECTOR_DB_URL: str = "http://localhost:6333"
    EMBEDDING_DIMENSION: int = 1536
    SIMILARITY_THRESHOLD: float = 0.70
    TOP_K: int = 5
    
    # Observability & Metrics
    ENABLE_TELEMETRY: bool = True
    PROMETHEUS_PORT: int = 9090

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


settings = Settings()
