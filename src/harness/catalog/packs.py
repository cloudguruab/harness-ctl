"""Local registry of projects you work in.

A pack is a project directory outside this repo. The registry stores paths.
It does not copy project files into harness-ctl.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from harness.errors import PackError

REGISTRY = Path(".harness/packs.json")


@dataclass(frozen=True)
class Pack:
    name: str
    path: Path


def registry_path(root: Path) -> Path:
    return root / REGISTRY


def load(root: Path) -> list[Pack]:
    path = registry_path(root)
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    packs: list[Pack] = []
    for item in data.get("packs", []):
        packs.append(Pack(name=str(item["name"]), path=Path(item["path"])))
    return packs


def _save(root: Path, packs: list[Pack]) -> None:
    path = registry_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {"packs": [{"name": pack.name, "path": str(pack.path)} for pack in packs]}
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def add(root: Path, project: Path, name: str | None = None) -> Pack:
    """Register a project directory. Reject a missing path."""
    target = project.expanduser().resolve()
    if not target.is_dir():
        raise PackError(f"not a directory: {target}")
    pack_name = name or target.name
    if not pack_name or "/" in pack_name:
        raise PackError("pack name must be a single path segment")
    kept = [pack for pack in load(root) if pack.name != pack_name]
    pack = Pack(name=pack_name, path=target)
    kept.append(pack)
    _save(root, kept)
    return pack


def remove(root: Path, name: str) -> bool:
    packs = load(root)
    kept = [pack for pack in packs if pack.name != name]
    if len(kept) == len(packs):
        return False
    _save(root, kept)
    return True


def validate(root: Path) -> list[str]:
    """Return a problem for each registered path that is not a directory."""
    errors: list[str] = []
    for pack in load(root):
        if not pack.path.is_dir():
            errors.append(f"{pack.name}: path is not a directory: {pack.path}")
    return errors
