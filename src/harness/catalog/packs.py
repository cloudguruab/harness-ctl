"""Skill-bundle packs.

A pack is a git checkout with a lola-style skill bundle. The registry stores a
name and a path. It does not copy the bundle into harness-ctl. The core does
not import pack code.
"""

from __future__ import annotations

import json
import subprocess
from dataclasses import dataclass
from pathlib import Path

from harness.catalog import registry
from harness.errors import PackError

REGISTRY = Path(".harness/packs.json")
KEY = "packs"
LOCAL = Path("packs")


@dataclass(frozen=True)
class Pack:
    name: str
    path: Path
    source: str


def registry_path(root: Path) -> Path:
    return root / REGISTRY


def _manifest_errors(path: Path) -> list[str]:
    manifest = path / "plugin.json"
    if not manifest.is_file():
        return [f"{path}: missing plugin.json"]
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"{path}: invalid plugin.json: {exc}"]
    if not isinstance(data, dict) or not data.get("name"):
        return [f"{path}: plugin.json needs a name"]
    return []


def _skill_errors(path: Path) -> list[str]:
    skills = path / "skills"
    if not skills.is_dir() or not any(skills.glob("*/SKILL.md")):
        return [f"{path}: needs skills/<name>/SKILL.md"]
    return []


def bundle_errors(path: Path) -> list[str]:
    """Return problems when `path` is not a skill bundle."""
    if not path.is_dir():
        return [f"not a directory: {path}"]
    return _manifest_errors(path) + _skill_errors(path)


def write_manifest(path: Path, name: str) -> bool:
    """Write `plugin.json` when the checkout does not have one.

    Return True when this call creates the file. An existing file stays as it is.
    """
    manifest = path / "plugin.json"
    if manifest.exists():
        return False
    payload = {
        "name": name,
        "version": "0.1.0",
        "description": f"Skill bundle {name}.",
    }
    manifest.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return True


def is_git_checkout(path: Path) -> bool:
    result = subprocess.run(
        ["git", "-C", str(path), "rev-parse", "--is-inside-work-tree"],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.returncode == 0 and result.stdout.strip() == "true"


def discover_local(root: Path) -> list[Pack]:
    """Find committed bundles under `packs/`."""
    base = root / LOCAL
    if not base.is_dir():
        return []
    found: list[Pack] = []
    for path in sorted(base.iterdir()):
        if path.is_dir() and (path / "plugin.json").is_file():
            found.append(Pack(name=path.name, path=path.resolve(), source="local"))
    return found


def load_registered(root: Path) -> list[Pack]:
    return [
        Pack(name=name, path=path, source="registered")
        for name, path in registry.load(registry_path(root), KEY)
    ]


def load(root: Path) -> list[Pack]:
    """Return local bundles, then registered bundles that do not reuse a name."""
    local = discover_local(root)
    names = {pack.name for pack in local}
    extra = [pack for pack in load_registered(root) if pack.name not in names]
    return local + extra


def add(root: Path, project: Path, name: str | None = None) -> Pack:
    """Register an external skill-bundle checkout.

    Write `plugin.json` in that checkout when the file is missing.
    Do not replace an existing manifest.
    """
    target = project.expanduser().resolve()
    if not target.is_dir():
        raise PackError(f"not a directory: {target}")
    if not is_git_checkout(target):
        raise PackError(f"not a git checkout: {target}")
    skill_problems = _skill_errors(target)
    if skill_problems:
        raise PackError(skill_problems[0])
    pack_name = name or target.name
    if not pack_name or "/" in pack_name:
        raise PackError("pack name must be a single path segment")
    if any(pack.name == pack_name for pack in discover_local(root)):
        raise PackError(f"local pack already uses the name {pack_name}")
    if (target / "plugin.json").exists():
        manifest_problems = _manifest_errors(target)
        if manifest_problems:
            raise PackError(manifest_problems[0])
    else:
        write_manifest(target, pack_name)
    registry.upsert(registry_path(root), KEY, pack_name, target)
    return Pack(name=pack_name, path=target, source="registered")


def remove(root: Path, name: str) -> bool:
    if any(pack.name == name for pack in discover_local(root)):
        raise PackError(f"{name} is a local pack. Remove the folder to delete it.")
    return registry.remove(registry_path(root), KEY, name)


def validate(root: Path) -> list[str]:
    """Check local and registered bundles."""
    errors: list[str] = []
    for pack in discover_local(root):
        errors.extend(f"{pack.name}: {item}" for item in bundle_errors(pack.path))
    for pack in load_registered(root):
        if not pack.path.is_dir():
            errors.append(f"{pack.name}: path is not a directory: {pack.path}")
            continue
        if not is_git_checkout(pack.path):
            errors.append(f"{pack.name}: not a git checkout: {pack.path}")
        errors.extend(f"{pack.name}: {item}" for item in bundle_errors(pack.path))
    return errors


def skill_roots(root: Path) -> list[Path]:
    """Return each pack `skills/` directory that exists."""
    roots: list[Path] = []
    for pack in load(root):
        skills = pack.path / "skills"
        if skills.is_dir():
            roots.append(skills)
    return roots
