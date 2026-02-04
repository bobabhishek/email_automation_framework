import logging
import sys
from pathlib import Path


def get_logger(name: str) -> logging.Logger:
    """
    #1 Central logger factory
    #2 Logs to both console and app.log
    """

    logger = logging.getLogger(name)

    #3 Prevent duplicate handlers
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    #4 Common log format
    formatter = logging.Formatter(
        "[%(levelname)s] %(asctime)s | %(name)s | %(message)s"
    )

    #5 Console logging
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)

    #6 File logging (app.log in project root)
    log_file = Path("app.log")
    file_handler = logging.FileHandler(log_file, mode="a", encoding="utf-8")
    file_handler.setFormatter(formatter)

    #7 Attach handlers
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger
