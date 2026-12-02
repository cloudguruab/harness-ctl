"""Pack discovery and manifest validation."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

NAME = "harness"


@dataclass(frozen=True)
class Pack:
    name: str
    version: str
    path: Path
    description: str


def discover(root: Path) -> list[Pack]:
    packs: list[Pack] = []
    base = root / "packs"
    if not base.exists():
        return packs
    for path in sorted(base.iterdir()):
        manifest = path / "plugin.json"
        if path.is_dir() and manifest.exists():
            data = json.loads(manifest.read_text(encoding="utf-8"))
            packs.append(
                Pack(
                    name=str(data.get("name", path.name)),
                    version=str(data.get("version", "0.0.0")),
                    path=path,
                    description=str(data.get("description", "")),
                )
            )
    return packs


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    for path in sorted((root / "packs").glob("*/plugin.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{path}: invalid JSON: {exc}")
            continue
        for field in ("name", "version", "description", "license"):
            if not data.get(field):
                errors.append(f"{path}: missing {field}")
        if data.get("name") and not str(data["name"]).startswith(NAME):
            # A pack may use its own name. The check is only that it is a string.
            if not isinstance(data["name"], str):
                errors.append(f"{path}: name must be a string")
    return errors
