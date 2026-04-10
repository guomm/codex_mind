from functools import lru_cache
from pathlib import Path

from pydantic import BaseSettings


class Settings(BaseSettings):
    app_name: str = "codex-mind-stock-platform"
    database_url: str = "sqlite:///./codex_mind.db"
    data_dir: Path = Path("./data")
    timezone: str = "Asia/Shanghai"

    class Config:
        env_file = ".env"
        env_prefix = "CODEX_MIND_"


@lru_cache()
def get_settings() -> Settings:
    return Settings()

