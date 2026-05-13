import logging
import os
import sys

from logging.handlers import RotatingFileHandler

from .utils import LogSettings, RFHSettings
from .utils import formats as fmt


_log_settings = LogSettings()
_rfh_settings = RFHSettings()


def _resolve_logger_level(logger: logging.Logger, level : str = "DEBUG"):

    if (logger.level == logging.NOTSET) or (logger.level > logging.getLevelNamesMapping()[level]):
        logger.setLevel(level)
    
    return logger


def set_logger_level(name : str, level : int | str):
    """ Sets logger with `name` to `level` """
    logging.getLogger(name).setLevel(level)


def setup_path():
    """ Brute force env PYTHONPATH into `sys.path`, default is './' """
    path = os.path.abspath(os.getenv("PYTHONPATH", "."))
    if path not in sys.path:
        sys.path.insert(0, path)


def setup_file_logging(logger: logging.Logger = logging.getLogger()):
    """ Add `RotatingFileHandler` handler to provided `logger` with formatting """
    
    if not _log_settings.to_file:
        return
    
    logger    = _resolve_logger_level(logger, _rfh_settings.level)
    log_dir   = os.path.dirname(_rfh_settings.filename)
    formatter = fmt.__getattr__(_rfh_settings.fmt)
    
    if log_dir and not os.path.exists(log_dir):
        os.makedirs(log_dir, exist_ok=True)

    file_handler = RotatingFileHandler(
        filename    = _rfh_settings.filename,
        maxBytes    = _rfh_settings.maxBytes,
        backupCount = _rfh_settings.backupCount,
        encoding    = _rfh_settings.encoding,
        mode        = _rfh_settings.mode,
        delay       = _rfh_settings.delay,
        errors      = _rfh_settings.errors,
    )

    file_handler.setFormatter(formatter)
    file_handler.setLevel(_rfh_settings.level)
    logger.addHandler(file_handler)
    

def setup_console_logging(logger: logging.Logger = logging.getLogger()):
    """ Add `sys.stdout` stream to provided `logger` with formatting """
    
    if not _log_settings.to_console:
        return
    
    logger          = _resolve_logger_level(logger, _log_settings.level)
    formatter       = fmt.__getattr__(_log_settings.fmt)
    console_handler = logging.StreamHandler(sys.stdout)

    console_handler.setLevel(_log_settings.level)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)


def remove_handlers(logger : logging.Logger):
    """ Clear handlers from provided `logger` """
    
    while logger.handlers:
        handler = logger.handlers.pop()
        handler.close()


def setup_logging():
    """ Setup root logger for console and file based on env variables described in `utils.config` """

    if not (_log_settings.to_file or _log_settings.to_console):
        return
    
    root_logger = logging.getLogger()
    
    remove_handlers(root_logger)
    setup_console_logging(root_logger)
    setup_file_logging(root_logger)
        

def setup_environment():
    """ Setup logging and PYTHONPATH """
    setup_path()
    setup_logging()
