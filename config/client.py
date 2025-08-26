import os
from configparser import ConfigParser
from pathlib import Path
from typing import Any, ClassVar, Optional

from dotenv import load_dotenv

load_dotenv()  # Load APP_ENV from .env file


class ConfigClient:
    _config: ClassVar[Optional[ConfigParser]] = None

    @classmethod
    def load_config(cls) -> None:
        env = os.getenv("APP_ENV", "local").lower()
        base_path = Path(__file__).parent

        base_config_file = base_path / "base.ini"
        env_config_file = base_path / env / "application.ini"

        config = ConfigParser()
        config.read(base_config_file)
        config.read(env_config_file)

        cls._config = config

    @classmethod
    def get_property(
        cls, key: str, section: str = "DEFAULT", default: Optional[str] = None
    ) -> Any:
        if cls._config is None:
            cls.load_config()
        if cls._config is not None:
            return cls._config[section].get(key, default)
