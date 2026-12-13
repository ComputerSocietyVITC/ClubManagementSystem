"""Application configuration loaded from environment variables / .env."""

from __future__ import annotations

from functools import lru_cache
from urllib.parse import quote_plus

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from the environment."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Application
    APP_ENV: str = "development"
    PROJECT_NAME: str = "Club Management System"
    VERSION: str = "0.1.0"
    PORT: int = 8080
    DEBUG: bool = True

    # Database
    DATABASE_URL: str | None = None
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_USER: str = "compsoc"
    DB_PASSWORD: str = "secretpassword"  # noqa: S105
    DB_NAME: str = "club_management"
    DB_SSLMODE: str = "disable"
    AUTO_CREATE_TABLES: bool = True

    # Auth
    JWT_SECRET: str = "change-me-to-a-long-random-string-at-least-32-chars"  # noqa: S105
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # CORS
    CORS_ORIGINS: str = "*"

    @property
    def sqlalchemy_database_uri(self) -> str:
        """Return the SQLAlchemy connection URI."""
        if self.DATABASE_URL:
            return self.DATABASE_URL
        password = quote_plus(self.DB_PASSWORD)
        return (
            f"postgresql+psycopg://{self.DB_USER}:{password}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}?sslmode={self.DB_SSLMODE}"
        )

    @property
    def cors_origins(self) -> list[str]:
        """Return the configured CORS origins as a list."""
        raw = self.CORS_ORIGINS.strip()
        if raw == "*":
            return ["*"]
        return [origin.strip() for origin in raw.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    """Return the cached application settings."""
    return Settings()


settings = get_settings()
