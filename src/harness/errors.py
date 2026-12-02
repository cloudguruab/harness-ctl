"""Harness errors."""

from __future__ import annotations


class HarnessError(Exception):
    """Base error for the harness."""


class ConfigError(HarnessError):
    """Configuration is missing or invalid."""


class LintError(HarnessError):
    """The linter found blocking problems."""


class ScaffoldError(HarnessError):
    """A scaffold target is missing or cannot be rendered."""


class GuardError(HarnessError):
    """A guard limit was exceeded."""


class SkillError(HarnessError):
    """A skill file is invalid."""


class PackError(HarnessError):
    """A pack manifest is invalid."""
