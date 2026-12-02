"""Auth client public surface."""

from __future__ import annotations

from functools import lru_cache

from django.conf import settings
from django.utils.module_loading import import_string

from .base import BaseAuthClient, Token

__all__ = ["BaseAuthClient", "Token", "get_auth_client"]


@lru_cache(maxsize=1)
def get_auth_client() -> BaseAuthClient:
    """Build the configured auth client once."""
    return import_string(settings.AUTH_CLIENT_CLASS)()
