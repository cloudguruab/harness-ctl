"""Skill catalog tests."""

from __future__ import annotations

from pathlib import Path

from harness.catalog import skills
from harness.errors import SkillError

ROOT = Path(__file__).resolve().parents[1]


def test_repo_skills_are_valid():
    assert skills.validate(ROOT) == []


def test_skills_are_discovered():
    found = skills.discover(ROOT)
    assert len(found) == 12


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
