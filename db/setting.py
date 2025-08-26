import logging
from functools import lru_cache
from typing import Optional

from pydantic import Field, PostgresDsn
from pydantic_settings import BaseSettings

from config.client import ConfigClient

logger = logging.getLogger(__name__)


class DBSettings(BaseSettings):
    DB_HOST: str = Field(
        default_factory=lambda: ConfigClient.get_property(key="HOST", section="DATABASE")
    )
    DB_PORT: int = Field(
        default_factory=lambda: int(ConfigClient.get_property(key="PORT", section="DATABASE"))
    )
    DB_NAME: str = Field(
        default_factory=lambda: ConfigClient.get_property(key="DB_NAME", section="DATABASE")
    )

    DB_USER: str
    DB_PASS: str

    DB_POOL_SIZE: int = 20
    DB_MAX_OVERFLOW: int = 10

    DATABASE_URL: Optional[PostgresDsn] = None

    @classmethod
    def load(cls) -> "DBSettings":
        # Load the configuration from environment variables or config files
        username = ConfigClient.get_property("USERNAME", section="DATABASE")
        password = ConfigClient.get_property("PASSWORD", section="DATABASE")

        if not username or not password:
            raise ValueError("Database credentials are not set in the configuration.")

        return cls(DB_USER=username, DB_PASS=password)

    def get_db_url(self) -> str:
        return (
            str(self.DATABASE_URL)
            if self.DATABASE_URL is not None
            else f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )

    def get_db_url_sync(self) -> str:
        return (
            f"postgresql+psycopg2://{self.DB_USER}:{self.DB_PASS}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )


@lru_cache()
def get_db_settings() -> DBSettings:
    return DBSettings.load()
