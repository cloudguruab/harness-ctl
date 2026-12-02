"""The Django scaffold target."""

from __future__ import annotations

import re
from pathlib import Path

from harness.errors import ScaffoldError
from harness.scaffold.render import render_tree

NAME = re.compile(r"^[a-z][a-z0-9_]*$")
REPO_ROOT = Path(__file__).resolve().parents[3]
TEMPLATE = Path("packs/django-starter/templates/backend")


def template_root() -> Path:
    root = REPO_ROOT / TEMPLATE
    if not root.exists():
        raise ScaffoldError(
            "django-starter template is missing. Run this command from a source checkout."
        )
    return root


def scaffold(
    name: str,
    path: Path,
    package: str = "api",
    force: bool = False,
) -> list[Path]:
    """Generate a Django backend at `path/backend`."""
    if not NAME.match(name):
        raise ScaffoldError("project name must start with a letter and use a-z, 0-9, or _")
    if not NAME.match(package):
        raise ScaffoldError("package name must start with a letter and use a-z, 0-9, or _")
    target = (Path(path).resolve() / "backend")
    context = {
        "project": name,
        "package": package,
        "secret_key": "change-me-before-production",
    }
    return render_tree(template_root(), target, context, force=force)
