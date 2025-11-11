"""Configuration management using Pydantic Settings"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings"""
    
    # API Settings
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    api_version: str = "0.1.0"
    cors_origins: list[str] = ["http://localhost:3000"]
    
    # Milvus Settings
    milvus_host: str = "localhost"
    milvus_port: int = 19530
    collection_name: str = "sec_10k_chunks"
    
    # Embedding Settings
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    embedding_dimension: int = 384
    
    # LLM Settings
    llm_provider: str = "openai"
    llm_model: str = "gpt-3.5-turbo"
    openai_api_key: str = ""
    
    # Document Processing Settings
    chunk_size: int = 512
    chunk_overlap: int = 50
    max_chunk_length: int = 1000
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )


settings = Settings()
