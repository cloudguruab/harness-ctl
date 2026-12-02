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


def _copy_skills(source: Path, destination: Path, protected: set[str]) -> tuple[int, int]:
    installed = 0
    skipped = 0
    if not source.is_dir():
        return installed, skipped
    for item in sorted(source.iterdir()):
        skill = item / "SKILL.md"
        if not item.is_dir() or not skill.exists():
            skipped += 1
            continue
        if item.name in protected:
            skipped += 1
            continue
        target = destination / item.name
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(item, target)
        installed += 1
        protected.add(item.name)
    return installed, skipped


def _prune(destination: Path, keep: set[str]) -> None:
    """Remove generated skill folders that no current source still provides."""
    for item in destination.iterdir():
        if not item.is_dir() or item.name in keep:
            continue
        shutil.rmtree(item)


def install(root: Path) -> InstallResult:
    """Copy core skills, then pack skills, into `.opencode/skills/`.

    Core skill names win. `private/` stays in place. A generated skill folder
    that is no longer in `skills/` or in a pack is removed.
    """
    from harness.catalog.packs import skill_roots

    destination = root / ".opencode/skills"
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "private").mkdir(parents=True, exist_ok=True)
    protected = {"private"}
    installed, skipped = _copy_skills(root / "skills", destination, protected)
    for source in skill_roots(root):
        added, missed = _copy_skills(source, destination, protected)
        installed += added
        skipped += missed
    _prune(destination, protected)
    return InstallResult(installed, skipped, destination)
