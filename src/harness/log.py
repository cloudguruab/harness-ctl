"""Logging setup."""

from __future__ import annotations

import logging

from harness import const


def get_logger(name: str) -> logging.Logger:
    """Return a module logger.

    The root logger stays untouched. Call `configure` once from the CLI.
    """
    return logging.getLogger(name)


def configure(level: str | None = None) -> None:
    """Configure a single console handler on the harness logger."""
    value = (level or const.env("LOG_LEVEL", const.DEFAULT_LOG_LEVEL) or "WARNING").upper()
    logger = logging.getLogger("harness")
    logger.setLevel(value)
    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter("%(levelname)s %(name)s: %(message)s"))
        logger.addHandler(handler)
    logger.propagate = False
