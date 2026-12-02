"""Skill discovery and validation."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

from harness import const
from harness.errors import SkillError

NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
MAX_LINES = const.DEFAULT_MAX_FILE_LINES


@dataclass(frozen=True)
class Skill:
    name: str
    description: str
    path: Path
    private: bool


def parse_frontmatter(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        raise SkillError(f"{path}: missing YAML frontmatter")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise SkillError(f"{path}: frontmatter is not closed")
    data = yaml.safe_load(parts[1]) or {}
    if not isinstance(data, dict):
        raise SkillError(f"{path}: frontmatter must be a mapping")
    return data


def discover(root: Path, include_private: bool = True) -> list[Skill]:
    """Find skills one level under `skills/` and under the private folder."""
    roots: list[tuple[Path, bool]] = [(root / "skills", False)]
    if include_private:
        roots.append((root / ".opencode/skills/private", True))
    found: list[Skill] = []
    for base, private in roots:
        if not base.exists():
            continue
        for path in sorted(base.glob("*/SKILL.md")):
            data = parse_frontmatter(path)
            found.append(
                Skill(
                    name=str(data.get("name", path.parent.name)),
                    description=str(data.get("description", "")),
                    path=path,
                    private=private,
                )
            )
    return found


def validate(root: Path, include_private: bool = True) -> list[str]:
    """Return every problem found in the skill folders."""
    errors: list[str] = []
    names: dict[str, Path] = {}
    descriptions: dict[str, Path] = {}
    for skill in discover(root, include_private=include_private):
        if not NAME.match(skill.name):
            errors.append(f"{skill.path}: name {skill.name!r} must be lowercase and hyphenated")
        if skill.path.parent.name != skill.name:
            errors.append(
                f"{skill.path}: folder {skill.path.parent.name!r} does not match name {skill.name!r}"
            )
        if not skill.description:
            errors.append(f"{skill.path}: description is empty")
        elif skill.description in descriptions:
            errors.append(f"{skill.path}: description duplicates {descriptions[skill.description]}")
        else:
            descriptions[skill.description] = skill.path
        if skill.name in names:
            errors.append(f"{skill.path}: name duplicates {names[skill.name]}")
        else:
            names[skill.name] = skill.path
        line_count = len(skill.path.read_text(encoding="utf-8").splitlines())
        if line_count > MAX_LINES:
            errors.append(f"{skill.path}: {line_count} lines exceeds the {MAX_LINES} limit")
        errors.extend(_check_links(skill.path))
    return errors


def _check_links(path: Path) -> list[str]:
    errors: list[str] = []
    for target in LINK.findall(path.read_text(encoding="utf-8")):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        clean = target.split("#", 1)[0]
        if not clean:
            continue
        if not (path.parent / clean).resolve().exists():
            errors.append(f"{path}: link target does not exist: {target}")
    return errors


def new_skill(root: Path, name: str, private: bool = False) -> Path:
    """Create a minimal skill folder and return the SKILL.md path."""
    if not NAME.match(name):
        raise SkillError("skill name must be lowercase and hyphenated")
    base = root / (".opencode/skills/private" if private else "skills")
    target = base / name / "SKILL.md"
    if target.exists():
        raise SkillError(f"skill already exists: {target}")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        f"""---
name: {name}
description: Describe when an agent should load this skill.
---

# {name.replace("-", " ").title()}

## When to use

State the trigger.

## Workflow

1. Inspect the relevant files.
2. Make the smallest correct change.
3. Run the project checks.

## Guardrails

- Preserve local conventions.
- Do not commit secrets.
""",
        encoding="utf-8",
    )
    return target
