"""HTTP auth client.

The base URL and timeout come from the environment. Missing configuration
stops startup with a clear error.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request

from .base import BaseAuthClient, Token


class CloudAuthClient(BaseAuthClient):
    name = "cloud"

    def __init__(self) -> None:
        base_url = os.environ.get("AUTH_BASE_URL")
        if not base_url:
            raise RuntimeError("AUTH_BASE_URL is required for CloudAuthClient")
        self.base_url = base_url.rstrip("/")
        self.timeout = float(os.environ.get("AUTH_TIMEOUT", "10"))

    def call_api(self, action: str, **kwargs: str) -> Token:
        body = json.dumps({"action": action, **kwargs}).encode("utf-8")
        request = urllib.request.Request(
            f"{self.base_url}/{action}",
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                payload = json.loads(response.read().decode("utf-8"))
        except urllib.error.URLError as exc:
            raise RuntimeError(f"auth request failed: {exc}") from exc
        return Token(access=payload["access"], refresh=payload["refresh"])
