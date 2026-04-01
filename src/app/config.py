from dataclasses import dataclass
import os

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    bot_token: str
    db_path: str


def load_settings() -> Settings:
    load_dotenv()
    bot_token = os.getenv("BOT_TOKEN", "").strip()
    db_path = os.getenv("DB_PATH", "data/bot.db").strip()

    if not bot_token:
        raise RuntimeError("BOT_TOKEN is not set in .env")

    return Settings(bot_token=bot_token, db_path=db_path)
