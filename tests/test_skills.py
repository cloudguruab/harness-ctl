"""Skill catalog tests."""

from __future__ import annotations

from pathlib import Path

from harness.catalog import skills
from harness.errors import SkillError

ROOT = Path(__file__).resolve().parents[1]


def test_repo_skills_are_valid():
    assert skills.validate(ROOT) == []


def test_public_skills_are_discovered():
    public = [skill for skill in skills.discover(ROOT) if not skill.private]
    assert len(public) == 11


PRIVATE_NAMES = {
    "design-ephemeral-environments",
    "investigate-runner-sprawl",
    "debug-cloud-networking",
    "validate-vm-migrations",
    "python-advanced",
}


def test_private_names_are_not_published():
    public = {path.name for path in (ROOT / "skills").iterdir() if path.is_dir()}
    assert public.isdisjoint(PRIVATE_NAMES)


def test_local_private_folder_stays_untracked():
    private_root = ROOT / ".opencode/skills/private"
    if not private_root.exists():
        return
    present = {path.parent.name for path in private_root.glob("*/SKILL.md")}
    if not present:
        return
    private = {skill.name for skill in skills.discover(ROOT) if skill.private}
    public = {skill.name for skill in skills.discover(ROOT) if not skill.private}
    assert present <= private
    assert present.isdisjoint(public)


def test_new_skill_creates_valid_file(tmp_path):
    path = skills.new_skill(tmp_path, "my-skill")
    assert path.exists()
    assert skills.validate(tmp_path) == []


def test_bad_name_is_rejected(tmp_path):
    try:
        skills.new_skill(tmp_path, "Bad Name")
    except SkillError:
        return
    raise AssertionError("bad skill name was accepted")
