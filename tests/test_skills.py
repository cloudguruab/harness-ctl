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


def test_private_skills_are_discovered():
    private = {skill.name for skill in skills.discover(ROOT) if skill.private}
    assert {
        "design-ephemeral-environments",
        "investigate-runner-sprawl",
        "debug-cloud-networking",
        "validate-vm-migrations",
    } <= private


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
