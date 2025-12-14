"""
Backend Configuration Settings
Manages environment variables and application configuration using Pydantic Settings
"""
from typing import List, Union
from pydantic_settings import BaseSettings
from pydantic import Field, validator


class Settings(BaseSettings):
    """Application configuration settings loaded from environment variables"""

    # Application
    app_name: str = "Phase 2 Todo API"
    app_version: str = "1.0.0"
    environment: str = Field(default="development", env="ENVIRONMENT")
    debug: bool = Field(default=True)

    # Database
    database_url: str = Field(
        ...,  # Required
        env="DATABASE_URL",
        description="PostgreSQL connection string",
    )

    # JWT Authentication
    jwt_secret: str = Field(
        ...,  # Required
        env="JWT_SECRET",
        description="Secret key for JWT token signing",
    )
    jwt_algorithm: str = Field(default="HS256", env="JWT_ALGORITHM")
    jwt_expiration_hours: int = Field(default=24, env="JWT_EXPIRATION_HOURS")

    # CORS
    cors_origins: Union[str, List[str]] = Field(
        default=["http://localhost:3000", "http://127.0.0.1:3000"],
        env="CORS_ORIGINS",
    )

    # Security
    password_min_length: int = 8
    bcrypt_rounds: int = 12  # Cost factor for password hashing

    # Pagination
    default_page_size: int = 100
    max_page_size: int = 1000

    @validator("cors_origins", pre=True, always=True)
    def parse_cors_origins(cls, v):
        """Parse CORS_ORIGINS from comma-separated string or list"""
        if v is None:
            return ["http://localhost:3000", "http://127.0.0.1:3000"]
        if isinstance(v, str):
            # Handle empty string
            if not v.strip():
                return ["http://localhost:3000", "http://127.0.0.1:3000"]
            return [origin.strip() for origin in v.split(",") if origin.strip()]
        return v

    @validator("environment")
    def validate_environment(cls, v):
        """Ensure environment is valid"""
        allowed = ["development", "production", "testing"]
        if v not in allowed:
            raise ValueError(f"Environment must be one of {allowed}")
        return v

    @validator("jwt_secret")
    def validate_jwt_secret(cls, v, values):
        """Ensure JWT secret is strong enough in production"""
        env = values.get("environment", "development")
        if env == "production" and len(v) < 32:
            raise ValueError("JWT_SECRET must be at least 32 characters in production")
        return v

    @validator("database_url")
    def validate_database_url(cls, v):
        """Ensure database URL is PostgreSQL"""
        if not v.startswith(("postgresql://", "postgresql+asyncpg://")):
            raise ValueError("DATABASE_URL must be a PostgreSQL connection string")
        return v

    class Config:
        """Pydantic settings configuration"""

        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False
        extra = "ignore"  # Ignore extra fields from .env file


# Global settings instance
settings = Settings()
