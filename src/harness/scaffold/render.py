"""Render a template tree with simple string substitution."""

from __future__ import annotations

import shutil
from pathlib import Path
from string import Template

from harness.errors import ScaffoldError

SKIP = {"__pycache__", ".DS_Store"}
SKIP_SUFFIX = {".pyc", ".pyo"}


def _destination(relative: Path, package: str) -> Path:
    parts = list(relative.parts)
    if parts and parts[0] == "api" and package != "api":
        parts[0] = package
    return Path(*parts)


def render_tree(
    source: Path,
    target: Path,
    context: dict[str, str],
    force: bool = False,
) -> list[Path]:
    """Copy and render `source` into `target`.

    Template files use `$name` placeholders. Unknown `$NAME` values are left
    alone, so shell and Dockerfile variables survive.
    """
    if not source.exists():
        raise ScaffoldError(f"template not found: {source}")
    if target.exists() and any(target.iterdir()) and not force:
        raise ScaffoldError(f"target is not empty: {target}")
    package = context.get("package", "api")
    written: list[Path] = []
    for item in sorted(source.rglob("*")):
        if any(part in SKIP for part in item.parts):
            continue
        if item.suffix in SKIP_SUFFIX:
            continue
        relative = _destination(item.relative_to(source), package)
        destination = target / relative
        if item.is_dir():
            destination.mkdir(parents=True, exist_ok=True)
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        if item.suffix in {".png", ".jpg", ".jpeg", ".gif", ".ico"}:
            shutil.copy2(item, destination)
        else:
            text = item.read_text(encoding="utf-8")
            destination.write_text(Template(text).safe_substitute(context), encoding="utf-8")
        written.append(destination)
    return written
