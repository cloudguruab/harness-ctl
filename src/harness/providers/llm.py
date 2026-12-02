"""LLM clients.

`LocalLLM` is deterministic and offline. `CloudLLM` posts to an OpenAI-compatible
chat endpoint. Callers select one with `HARNESS_LLM_CLASS`.
"""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from abc import ABC, abstractmethod
from typing import Any

from harness import const


class BaseLLM(ABC):
    """Contract for a chat client."""

    name = "base"

    def id(self) -> str:
        """Stable identifier for logs and caches."""
        return self.to_string()

    def to_string(self) -> str:
        return f"{self.__class__.__name__}(name={self.name})"

    @abstractmethod
    def call_api(self, prompt: str) -> str:
        """Send one prompt and return text."""


class LocalLLM(BaseLLM):
    """Offline client. Returns a predictable answer so tests can assert on it."""

    name = "local"

    def call_api(self, prompt: str) -> str:
        return f"[local] {prompt.strip()}"


class CloudLLM(BaseLLM):
    """Minimal OpenAI-compatible client. Fails closed when config is missing."""

    name = "cloud"

    def __init__(self) -> None:
        self.endpoint = const.env("LLM_ENDPOINT", "https://api.openai.com/v1/chat/completions")
        self.model = const.env("LLM_MODEL", "gpt-4o-mini")
        self.api_key = const.env("LLM_API_KEY")
        self.timeout = float(const.env("LLM_TIMEOUT", "30") or 30)

    def call_api(self, prompt: str) -> str:
        if not self.api_key:
            raise RuntimeError("HARNESS_LLM_API_KEY is not set")
        body: dict[str, Any] = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
        }
        request = urllib.request.Request(
            self.endpoint or "",
            data=json.dumps(body).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                payload = json.loads(response.read().decode("utf-8"))
        except urllib.error.URLError as exc:
            raise RuntimeError(f"LLM request failed: {exc}") from exc
        return payload["choices"][0]["message"]["content"]


def load_client(path: str | None = None) -> BaseLLM:
    """Load an LLM client from a dotted path or the environment."""
    from harness.config import import_string

    target = path or const.env("LLM_CLASS", const.DEFAULT_LLM_CLASS) or const.DEFAULT_LLM_CLASS
    return import_string(target)()  # type: ignore[return-value]
