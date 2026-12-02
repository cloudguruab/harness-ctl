"""Materialize skills for OpenCode."""

from __future__ import annotations

import shutil
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class InstallResult:
    installed: int
    skipped: int
    destination: Path


def install(root: Path) -> InstallResult:
    """Copy `skills/*` into `.opencode/skills/` and keep `private/` intact."""
    source = root / "skills"
    destination = root / ".opencode/skills"
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "private").mkdir(parents=True, exist_ok=True)
    installed = 0
    skipped = 0
    if not source.exists():
        return InstallResult(0, 0, destination)
    for item in sorted(source.iterdir()):
        skill = item / "SKILL.md"
        if not item.is_dir() or not skill.exists():
            skipped += 1
            continue
        target = destination / item.name
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(item, target)
        installed += 1
    return InstallResult(installed, skipped, destination)
