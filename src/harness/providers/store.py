"""Store clients.

The harness writes small JSON documents. The local store writes files. A cloud
store can implement the same contract.
"""

from __future__ import annotations

import json
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any

from harness import const


class BaseStore(ABC):
    """Contract for a JSON document store."""

    name = "base"

    def id(self) -> str:
        return self.to_string()

    def to_string(self) -> str:
        return f"{self.__class__.__name__}(name={self.name})"

    @abstractmethod
    def call_api(self, action: str, key: str, value: Any = None) -> Any:
        """Run a store action."""


class LocalStore(BaseStore):
    """File-backed store under the repo `.harness/` folder."""

    name = "local"

    def __init__(self, root: Path | None = None) -> None:
        self.root = root or Path(const.env("STORE_ROOT", ".harness") or ".harness")

    def _path(self, key: str) -> Path:
        safe = key.replace("/", "__")
        return self.root / f"{safe}.json"

    def call_api(self, action: str, key: str, value: Any = None) -> Any:
        path = self._path(key)
        if action == "get":
            if not path.exists():
                return None
            return json.loads(path.read_text(encoding="utf-8"))
        if action == "set":
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(value, indent=2, sort_keys=True), encoding="utf-8")
            return value
        if action == "delete":
            path.unlink(missing_ok=True)
            return None
        raise ValueError(f"unknown store action: {action}")


def load_client(path: str | None = None) -> BaseStore:
    from harness.config import import_string

    target = (
        path or const.env("STORE_CLASS", const.DEFAULT_STORE_CLASS) or const.DEFAULT_STORE_CLASS
    )
    return import_string(target)()  # type: ignore[return-value]
