"""Load lint rules from data files."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from harness.errors import ConfigError

DATA_DIR = Path(__file__).resolve().parent / "data"
PROFILES = ("ste", "slop", "all")


def available_profiles() -> tuple[str, ...]:
    return PROFILES


def resolve(profile: str) -> list[str]:
    """Turn a profile name into the rule files to load."""
    if profile not in PROFILES:
        raise ConfigError(f"unknown profile {profile!r}; choose from {', '.join(PROFILES)}")
    if profile == "all":
        return ["ste", "slop"]
    return [profile]


def load(profile: str) -> list[dict[str, Any]]:
    """Load and validate every rule in a profile."""
    rules: list[dict[str, Any]] = []
    for name in resolve(profile):
        path = DATA_DIR / f"{name}.yaml"
        if not path.exists():
            raise ConfigError(f"missing rule file: {path}")
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        for rule in data.get("rules", []):
            if "id" not in rule or "type" not in rule:
                raise ConfigError(f"{path}: each rule needs an id and a type")
            rule.setdefault("severity", "warning")
            if rule["severity"] not in {"error", "warning"}:
                raise ConfigError(f"{path}: bad severity in {rule['id']}")
            rules.append(rule)
    return rules
