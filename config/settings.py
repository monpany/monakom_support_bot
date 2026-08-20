import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    app_name: str = os.getenv("APP_NAME", "Cashier Support Bot")
    debug: bool = os.getenv("DEBUG", "False").lower() in {"1", "true", "yes"}
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    bot_token: str = os.getenv("BOT_TOKEN", "")


settings = Settings()
