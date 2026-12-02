"""Django starter copy tests."""

from __future__ import annotations

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "packs/django-starter/templates/backend"


def test_template_exists():
    assert (TEMPLATE / "manage.py").exists()
    assert (TEMPLATE / "api/settings/local.py").exists()
    assert (TEMPLATE / "api/core/migrations/0001_initial.py").exists()
    assert (TEMPLATE / ".env.example").exists()
    assert not (TEMPLATE / ".env").exists()


def test_copy_matches_template(tmp_path):
    target = tmp_path / "myapp" / "backend"
    shutil.copytree(TEMPLATE, target)
    assert (target / "manage.py").read_text() == (TEMPLATE / "manage.py").read_text()
    assert (target / "api/settings/base.py").exists()
    assert (target / "api/clients/auth/local.py").exists()
    assert (target / "api/db/views.py").exists()
