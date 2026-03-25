import json
import logging
import logging.config
import os
import sys
from logging.handlers import RotatingFileHandler

from .config import (CONSOLE_FORMAT, FILE_CONFIG, FILE_FORMAT, QUIET_LOGGERS,
                     SETTINGS)


def setup_path():
    path = os.path.abspath(SETTINGS.pythonpath)
    if path not in sys.path:
        sys.path.insert(0, path)


# TODO add separate level for file logs
def setup_file_handler(logger: logging.Logger):
    log_dir = os.path.dirname(SETTINGS.log_file)
    if log_dir and not os.path.exists(log_dir):
        os.makedirs(log_dir, exist_ok=True)

    handler = RotatingFileHandler(**FILE_CONFIG)
    handler.setFormatter(logging.Formatter(**FILE_FORMAT)) # type: ignore[arg-type]
    logger.addHandler(handler)


def silence_noisy_loggers(name : str, level : int):
    logging.getLogger(name).setLevel(level)


def setup_logging():
    
    root_logger = logging.getLogger()
    
    while root_logger.handlers:
        handler = root_logger.handlers.pop()
        handler.close()

    # Load logging configuration from a JSON file if specified
    if SETTINGS.log_config:
        if not os.path.exists(SETTINGS.log_config):
            raise FileNotFoundError(f"Logging configuration file not found: {SETTINGS.log_config}")
        
        with open(SETTINGS.log_config, 'r') as f:
            config = json.load(f)
        
        logging.config.dictConfig(config)


    root_logger.setLevel(getattr(logging, SETTINGS.log_level.upper(), logging.INFO))

    if SETTINGS.log_to_console:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(logging.Formatter(**CONSOLE_FORMAT)) # type: ignore[arg-type]
        root_logger.addHandler(console_handler)

    if SETTINGS.log_to_file:
        setup_file_handler(root_logger)
    
    for name, level in QUIET_LOGGERS.items():
        silence_noisy_loggers(name, level)


def setup_environment(): 
    setup_path()
    setup_logging()


if __name__ == "__main__":
    setup_environment()
    logging.info("Logging setup complete.")