"""Pack registry tests."""

from __future__ import annotations

import subprocess

from harness.catalog import packs
from harness.errors import PackError


def _git(path) -> None:
    subprocess.run(["git", "init"], cwd=path, check=True, capture_output=True)


def _bundle(path) -> None:
    path.mkdir()
    (path / "plugin.json").write_text('{"name": "demo", "version": "0.1.0"}\n')
    skill = path / "skills" / "demo-skill"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text("---\nname: demo-skill\ndescription: Demo.\n---\n\n# Demo\n")
    _git(path)


def test_add_list_and_remove(tmp_path):
    bundle = tmp_path / "demo"
    _bundle(bundle)
    root = tmp_path / "harness"
    root.mkdir()
    packs.add(root, bundle, name="demo")
    found = packs.load(root)
    assert len(found) == 1
    assert found[0].name == "demo"
    assert found[0].path == bundle.resolve()
    assert found[0].source == "registered"
    assert packs.validate(root) == []
    assert packs.remove(root, "demo")
    assert packs.load(root) == []


def test_plain_directory_is_rejected(tmp_path):
    project = tmp_path / "app"
    project.mkdir()
    try:
        packs.add(tmp_path, project)
    except PackError as exc:
        assert "plugin.json" in str(exc)
        return
    raise AssertionError("a plain directory was accepted as a pack")


def test_validate_reports_a_deleted_pack(tmp_path):
    bundle = tmp_path / "demo"
    _bundle(bundle)
    packs.add(tmp_path, bundle)
    for child in sorted(bundle.rglob("*"), reverse=True):
        if child.is_file():
            child.unlink()
        else:
            child.rmdir()
    bundle.rmdir()
    errors = packs.validate(tmp_path)
    assert errors
    assert "demo" in errors[0]
