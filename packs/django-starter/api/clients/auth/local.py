"""Offline auth client for development and tests."""

from __future__ import annotations

from .base import BaseAuthClient, Token


class LocalAuthClient(BaseAuthClient):
    name = "local"

    def call_api(self, action: str, **kwargs: str) -> Token:
        return Token(access=f"local-{action}", refresh="local-refresh")
