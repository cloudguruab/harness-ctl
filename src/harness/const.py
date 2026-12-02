"""Environment names and defaults.

`HARNESS_*` wins. `MODSYS_*` is a fallback for users who keep the older
environment. No other module reads `os.environ` directly.
"""

from __future__ import annotations

import os

PREFIX = "HARNESS_"
FALLBACK_PREFIX = "MODSYS_"

DEFAULT_PROFILE = "all"
DEFAULT_MAX_FILE_LINES = 1500
DEFAULT_MAX_PR_LINES = 500
DEFAULT_LOG_LEVEL = "WARNING"
DEFAULT_LLM_CLASS = "harness.providers.llm.LocalLLM"
DEFAULT_STORE_CLASS = "harness.providers.store.LocalStore"
DEFAULT_PRIVATE_DIR = ".opencode/skills/private"
DEFAULT_PUBLIC_SKILLS = "skills"


def env(name: str, default: str | None = None) -> str | None:
    """Read a harness variable, then the modsys fallback, then a default."""
    value = os.environ.get(f"{PREFIX}{name}")
    if value is None:
        value = os.environ.get(f"{FALLBACK_PREFIX}{name}")
    return default if value is None else value


def env_int(name: str, default: int) -> int:
    value = env(name)
    if value is None:
        return default
    try:
        return int(value)
    except ValueError as exc:
        raise ValueError(f"{PREFIX}{name} must be an integer, got {value!r}") from exc
