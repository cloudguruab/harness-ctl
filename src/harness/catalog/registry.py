"""Name-and-path registry stored as JSON."""

from __future__ import annotations

import json
from pathlib import Path


def load(path: Path, key: str) -> list[tuple[str, Path]]:
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    items = data.get(key, [])
    return [(str(item["name"]), Path(item["path"])) for item in items]


def save(path: Path, key: str, items: list[tuple[str, Path]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {key: [{"name": name, "path": str(item_path)} for name, item_path in items]}
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def upsert(path: Path, key: str, name: str, target: Path) -> None:
    kept = [(item_name, item_path) for item_name, item_path in load(path, key) if item_name != name]
    kept.append((name, target))
    save(path, key, kept)


def remove(path: Path, key: str, name: str) -> bool:
    items = load(path, key)
    kept = [(item_name, item_path) for item_name, item_path in items if item_name != name]
    if len(kept) == len(items):
        return False
    save(path, key, kept)
    return True
