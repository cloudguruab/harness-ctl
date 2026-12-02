"""Auth client contract."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Token:
    access: str
    refresh: str


class BaseAuthClient(ABC):
    """Contract for an auth provider."""

    name = "base"

    def id(self) -> str:
        return self.to_string()

    def to_string(self) -> str:
        return f"{self.__class__.__name__}(name={self.name})"

    @abstractmethod
    def call_api(self, action: str, **kwargs: str) -> Token:
        """Run an auth action and return a token pair."""
