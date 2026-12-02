"""Mode guard.

`duck` is read-only. The agent prompt is the first line of defense. This module
stores the selected mode so commands and hooks can check it.
"""

from __future__ import annotations

from pathlib import Path

from harness.errors import GuardError

MODES = ("duck", "scaffold")
STATE = Path(".harness-mode")


def set_mode(mode: str, root: Path) -> str:
    if mode not in MODES:
        raise GuardError(f"unknown mode {mode!r}; choose duck or scaffold")
    (root / STATE).write_text(f"{mode}\n", encoding="utf-8")
    return mode


def get_mode(root: Path) -> str:
    path = root / STATE
    if not path.exists():
        return "scaffold"
    value = path.read_text(encoding="utf-8").strip()
    return value if value in MODES else "scaffold"


def is_read_only(root: Path) -> bool:
    return get_mode(root) == "duck"
