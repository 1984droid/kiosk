# excede_sdk/logging.py
from __future__ import annotations

import logging
import os
from typing import Optional


def _create_root_logger() -> logging.Logger:
    level_name = os.getenv("EXCEDE_LOG_LEVEL", "INFO").upper()
    level = getattr(logging, level_name, logging.INFO)

    logger = logging.getLogger("excede_sdk")
    logger.setLevel(level)

    if not logger.handlers:
        handler = logging.StreamHandler()
        fmt = "%(asctime)s [%(levelname)s] [%(name)s] %(message)s"
        handler.setFormatter(logging.Formatter(fmt))
        logger.addHandler(handler)
        logger.propagate = False

    return logger


_root_logger = _create_root_logger()


def get_logger(name: Optional[str] = None) -> logging.Logger:
    if not name:
        return _root_logger
    return _root_logger.getChild(name)


def enable_httpx_debug() -> None:
    """
    Turn on very verbose HTTPX logging (request/response).
    Useful while debugging, noisy in production.
    """
    httpx_logger = logging.getLogger("httpx")
    httpx_logger.setLevel(logging.DEBUG)
    if not httpx_logger.handlers:
        handler = logging.StreamHandler()
        fmt = "%(asctime)s [%(levelname)s] [%(name)s] %(message)s"
        handler.setFormatter(logging.Formatter(fmt))
        httpx_logger.addHandler(handler)
