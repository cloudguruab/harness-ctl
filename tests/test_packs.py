"""Pack registry tests."""

from __future__ import annotations

from harness.catalog import packs
from harness.errors import PackError


def test_add_list_and_remove(tmp_path):
    project = tmp_path / "demo"
    project.mkdir()
    root = tmp_path / "harness"
    root.mkdir()
    packs.add(root, project, name="demo")
    found = packs.load(root)
    assert len(found) == 1
    assert found[0].name == "demo"
    assert found[0].path == project.resolve()
    assert packs.validate(root) == []
    assert packs.remove(root, "demo")
    assert packs.load(root) == []


def test_missing_path_is_rejected(tmp_path):
    try:
        packs.add(tmp_path, tmp_path / "missing")
    except PackError as exc:
        assert "not a directory" in str(exc)
        return
    raise AssertionError("missing pack path was accepted")


def test_validate_reports_a_deleted_project(tmp_path):
    project = tmp_path / "demo"
    project.mkdir()
    packs.add(tmp_path, project)
    project.rmdir()
    errors = packs.validate(tmp_path)
    assert errors
    assert "demo" in errors[0]
