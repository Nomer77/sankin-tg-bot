from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    bot_token: SecretStr
    db_path: Path = Path("data/bot.sqlite3")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


STARTING_BALANCE: int = 100
MIN_TOPUP: int = 1
MAX_TOPUP: int = 10_000
MIN_BET: int = 1
WIN_MULTIPLIER: int = 2
