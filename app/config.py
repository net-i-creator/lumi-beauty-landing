from dataclasses import dataclass
import os
from pathlib import Path


ENV_FILE = Path(__file__).resolve().parents[1] / ".env"


@dataclass(frozen=True)
class Settings:
    app_name: str
    telegram_bot_token: str | None
    telegram_chat_id: str | None


def _read_optional_env(name: str) -> str | None:
    value = os.getenv(name)
    if value is None:
        value = _read_optional_dotenv(name)
    if value is None or value.strip() == "":
        return None
    return value.strip()


def _read_optional_dotenv(name: str) -> str | None:
    if not ENV_FILE.exists():
        return None

    for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue

        key, value = stripped.split("=", 1)
        if key.strip() == name:
            return value.strip().strip("\"'")

    return None


def get_settings() -> Settings:
    return Settings(
        app_name=os.getenv("APP_NAME") or _read_optional_dotenv("APP_NAME") or "Lumi Beauty Studio",
        telegram_bot_token=_read_optional_env("TELEGRAM_BOT_TOKEN"),
        telegram_chat_id=_read_optional_env("TELEGRAM_CHAT_ID"),
    )
