"""Line budgets and PR size guards."""

from __future__ import annotations

import subprocess
from dataclasses import dataclass
from pathlib import Path

from harness.errors import GuardError

SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", "vendor", "dist", "build"}
TEXT_SUFFIX = {".py", ".md", ".sh", ".yaml", ".yml", ".toml", ".json", ".css", ".html"}
LOCKFILES = {"uv.lock", "poetry.lock", "package-lock.json", "yarn.lock", "Cargo.lock"}


@dataclass(frozen=True)
class FileSize:
    path: str
    lines: int


def file_sizes(root: Path, max_lines: int) -> list[FileSize]:
    """Return text files over the line budget."""
    violations: list[FileSize] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix not in TEXT_SUFFIX:
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        try:
            count = len(path.read_text(encoding="utf-8").splitlines())
        except UnicodeDecodeError:
            continue
        if count > max_lines:
            violations.append(FileSize(str(path.relative_to(root)), count))
    return violations


def _git(root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise GuardError(result.stderr.strip() or "git command failed")
    return result.stdout


def pr_size(base: str, max_lines: int, root: Path) -> tuple[int, list[tuple[str, int, int]]]:
    """Return added+deleted lines between `base` and HEAD."""
    output = _git(root, "diff", "--numstat", f"{base}...HEAD")
    total = 0
    files: list[tuple[str, int, int]] = []
    for line in output.splitlines():
        parts = line.split("\t")
        if len(parts) != 3:
            continue
        added, deleted, name = parts
        if name in LOCKFILES or name.endswith(".lock"):
            continue
        if added == "-" or deleted == "-":
            continue
        added_count = int(added)
        deleted_count = int(deleted)
        if added_count + deleted_count == 0:
            continue
        total += added_count + deleted_count
        files.append((name, added_count, deleted_count))
    return total, files
