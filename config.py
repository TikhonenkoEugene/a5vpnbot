"""Конфигурация бота."""
import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Config:
    """Настройки приложения."""

    bot_token: str
    database_url: str
    admin_username: str

    @classmethod
    def from_env(cls) -> "Config":
        return cls(
            bot_token=os.getenv("BOT_TOKEN", ""),
            database_url=os.getenv("DATABASE_URL", "postgresql://user:pwd123@localhost:5432/a5vpn"),
            admin_username=os.getenv("ADMIN_USERNAME", "admin"),
        )
