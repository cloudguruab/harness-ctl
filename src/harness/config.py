"""Typed configuration with one source of truth."""

from __future__ import annotations

from dataclasses import dataclass
from importlib import import_module

from harness import const


def import_string(path: str) -> type:
    """Import a dotted path and return the attribute."""
    module_path, _, name = path.rpartition(".")
    if not module_path:
        raise ValueError(f"not a dotted path: {path!r}")
    module = import_module(module_path)
    try:
        return getattr(module, name)
    except AttributeError as exc:
        raise ValueError(f"{path!r} does not name an attribute") from exc


@dataclass(frozen=True)
class Settings:
    profile: str
    max_file_lines: int
    max_pr_lines: int
    log_level: str
    llm_class: str
    store_class: str

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            profile=const.env("LINT_PROFILE", const.DEFAULT_PROFILE) or const.DEFAULT_PROFILE,
            max_file_lines=const.env_int("MAX_FILE_LINES", const.DEFAULT_MAX_FILE_LINES),
            max_pr_lines=const.env_int("MAX_PR_LINES", const.DEFAULT_MAX_PR_LINES),
            log_level=const.env("LOG_LEVEL", const.DEFAULT_LOG_LEVEL) or const.DEFAULT_LOG_LEVEL,
            llm_class=const.env("LLM_CLASS", const.DEFAULT_LLM_CLASS) or const.DEFAULT_LLM_CLASS,
            store_class=const.env("STORE_CLASS", const.DEFAULT_STORE_CLASS)
            or const.DEFAULT_STORE_CLASS,
        )


def load_llm(settings: Settings):
    """Load the configured LLM client class."""
    return import_string(settings.llm_class)()


def load_store(settings: Settings):
    """Load the configured store client class."""
    return import_string(settings.store_class)()
