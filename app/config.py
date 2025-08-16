import os
from functools import lru_cache
from pathlib import Path
from typing import Optional

from pydantic import ConfigDict
from pydantic_settings import BaseSettings

VERSION: str = "0.1.0"
API_ROUTE: str = "/api"


PROJECT_NAME = "fastapi-render.com"
VERSION = "0.1.0"
DESCRIPTION = "FastAPI application for rendering web pages with templates"
API_ROUTE = "/api"
APP_DIR = os.path.abspath(os.path.dirname(__file__))
PROJECT_DIR = Path(APP_DIR).parent
LOG_DIR = PROJECT_DIR.joinpath("log")
DATA_DIR = PROJECT_DIR.joinpath("data")
DATE_FORMAT = "%Y%m%d"
DATETIME_FORMAT = "%Y%m%d%H%M%S"


class Settings(BaseSettings):
    debug: bool = False
    api_key: Optional[str] = "this-is-a-very-secret-api-key"
    backend_cors_origins: Optional[str] = "*"
    # database
    sqlite_url: str = f"sqlite:///{DATA_DIR.joinpath('database.db')}"
    # datetime
    date_format: Optional[str] = "%Y-%m-%d"
    datetime_format: Optional[str] = "%Y-%m-%d %H:%M:%S"
    # logging
    debug_log: Optional[str] = "debug.log"
    error_log: Optional[str] = "error.log"
    log_max_bytes: Optional[int] = 100000
    log_backup_count: Optional[int] = 10
    # webapi - slack
    slack_bot_token: Optional[str] = "slack-token"
    slack_channel: Optional[str] = "random"
    slack_logging_channel: Optional[str] = None
    # swagger
    openapi_url: Optional[str] = None
    root_path: Optional[str] = "/"

    model_config = ConfigDict(
        env_file=os.path.join(PROJECT_DIR, ".env"),
        # env_file_encoding='utf-8',
        # case_sensitive=True
    )


@lru_cache()
def get_settings():
    return Settings()


settings = get_settings()
