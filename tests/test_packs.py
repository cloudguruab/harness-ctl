"""Pack registry tests."""

from __future__ import annotations

import json
import subprocess

import pytest

from harness.catalog import packs
from harness.errors import PackError
from harness.install.opencode import install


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
    with pytest.raises(PackError, match="git checkout"):
        packs.add(tmp_path, project)
    assert not (project / "plugin.json").exists()


def _skills_only(path, skill_name: str = "osm-build") -> None:
    skill = path / "skills" / skill_name
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text(
        f"---\nname: {skill_name}\ndescription: Build the bundle.\n---\n\n# Build\n"
    )


def test_add_writes_missing_manifest(tmp_path):
    bundle = tmp_path / "migration-skills"
    bundle.mkdir()
    _skills_only(bundle)
    _git(bundle)
    root = tmp_path / "harness"
    root.mkdir()
    pack = packs.add(root, bundle)
    data = json.loads((bundle / "plugin.json").read_text(encoding="utf-8"))
    assert data["name"] == "migration-skills"
    assert data["version"] == "0.1.0"
    assert pack.path == bundle.resolve()
    assert packs.validate(root) == []


def test_add_keeps_existing_manifest(tmp_path):
    bundle = tmp_path / "demo"
    _bundle(bundle)
    original = (bundle / "plugin.json").read_text(encoding="utf-8")
    packs.add(tmp_path, bundle)
    assert (bundle / "plugin.json").read_text(encoding="utf-8") == original


def test_add_does_not_replace_invalid_manifest(tmp_path):
    bundle = tmp_path / "demo"
    _bundle(bundle)
    (bundle / "plugin.json").write_text("{", encoding="utf-8")
    with pytest.raises(PackError, match=r"invalid plugin\.json"):
        packs.add(tmp_path, bundle)
    assert (bundle / "plugin.json").read_text(encoding="utf-8") == "{"


def test_skills_without_git_do_not_get_a_manifest(tmp_path):
    project = tmp_path / "loose"
    _skills_only(project, "one")
    with pytest.raises(PackError, match="git checkout"):
        packs.add(tmp_path, project)
    assert not (project / "plugin.json").exists()


def test_cli_add_writes_manifest_and_copies_skills(tmp_path, monkeypatch, capsys):
    from harness import cli

    bundle = tmp_path / "migration-skills"
    bundle.mkdir()
    _skills_only(bundle)
    _git(bundle)
    root = tmp_path / "harness"
    (root / "skills").mkdir(parents=True)
    (root / "pyproject.toml").write_text("[project]\nname = 'harness'\n", encoding="utf-8")
    monkeypatch.chdir(root)
    assert cli.main(["packs", "add", str(bundle)]) == 0
    data = json.loads((bundle / "plugin.json").read_text(encoding="utf-8"))
    assert data["name"] == "migration-skills"
    assert (root / ".opencode" / "skills" / "osm-build" / "SKILL.md").is_file()
    output = capsys.readouterr().out
    assert f"wrote {bundle.resolve() / 'plugin.json'}" in output
    assert f"registered migration-skills -> {bundle.resolve()}" in output
    assert str(root / ".opencode" / "skills") in output


def test_remove_then_install_drops_pack_skills(tmp_path):
    bundle = tmp_path / "demo"
    _bundle(bundle)
    root = tmp_path / "harness"
    (root / "skills").mkdir(parents=True)
    packs.add(root, bundle)
    install(root)
    assert (root / ".opencode" / "skills" / "demo-skill").is_dir()
    assert packs.remove(root, "demo")
    install(root)
    assert not (root / ".opencode" / "skills" / "demo-skill").exists()


def test_install_copies_pack_skills_and_drops_stale_ones(tmp_path):
    bundle = tmp_path / "demo"
    _bundle(bundle)
    root = tmp_path / "harness"
    core = root / "skills" / "core-skill"
    core.mkdir(parents=True)
    (core / "SKILL.md").write_text("---\nname: core-skill\ndescription: Core.\n---\n\n# Core\n")
    packs.add(root, bundle)
    stale = root / ".opencode" / "skills" / "stale-skill"
    stale.mkdir(parents=True)
    (stale / "SKILL.md").write_text("old\n", encoding="utf-8")
    private = root / ".opencode" / "skills" / "private" / "mine"
    private.mkdir(parents=True)
    (private / "SKILL.md").write_text("keep\n", encoding="utf-8")
    result = install(root)
    assert (root / ".opencode" / "skills" / "demo-skill" / "SKILL.md").is_file()
    assert (root / ".opencode" / "skills" / "core-skill" / "SKILL.md").is_file()
    assert not stale.exists()
    assert (private / "SKILL.md").is_file()
    assert result.installed == 2
    assert result.destination == root / ".opencode" / "skills"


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
