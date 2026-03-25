import logging

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    pythonpath    : str        = "."
    log_level     : str        = "INFO"
    log_file      : str        = "logs/app.log"
    log_config    : str | None = None
    log_to_file   : bool       = True
    log_to_console: bool       = True

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

SETTINGS = Settings()

FILE_CONFIG = {
    "filename"   : SETTINGS.log_file,
    "maxBytes"   : 5_000_000,
    "backupCount": 3,
    "encoding"   : "utf8",
}

FILE_FORMAT = {
    "fmt": "%(asctime)s | %(levelname)-8s | %(name)-25s | %(message)s",
    "datefmt": "%Y-%m-%d %H:%M:%S",
}

CONSOLE_FORMAT = {
    "fmt": "%(asctime)s | \033[1m%(levelname)-8s\033[0m | \033[36m%(name)-25s\033[0m | %(message)s",
    "datefmt": "%Y-%m-%d %H:%M:%S",
}

QUIET_LOGGERS = {
    "minio"     : logging.CRITICAL,
    "pika"      : logging.CRITICAL,
    "matplotlib": logging.WARNING
}