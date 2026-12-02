"""Database example app configuration."""

from __future__ import annotations

from django.apps import AppConfig


class DbConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "$package.db"
