"""Shared logging setup."""

import logging
import sys


def setup_logging(level: str = "INFO") -> logging.Logger:
    """Configure and return the chemmind root logger."""
    logger = logging.getLogger("chemmind")
    logger.setLevel(getattr(logging, level.upper(), logging.INFO))

    if not logger.handlers:
        handler = logging.StreamHandler(sys.stderr)
        handler.setFormatter(logging.Formatter(
            "[%(asctime)s] %(levelname)-7s %(name)s | %(message)s",
            datefmt="%H:%M:%S"
        ))
        logger.addHandler(handler)

    return logger


def get_logger(name: str = "chemmind") -> logging.Logger:
    """Get a logger for a specific module."""
    return logging.getLogger(name)