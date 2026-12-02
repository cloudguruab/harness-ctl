"""Guard tests."""

from __future__ import annotations

from harness.guard import mode, size


def test_file_size_budget(tmp_path):
    (tmp_path / "small.md").write_text("ok\n")
    (tmp_path / "large.md").write_text("line\n" * 501)
    violations = size.file_sizes(tmp_path, 500)
    assert len(violations) == 1
    assert violations[0].path == "large.md"


def test_virtualenv_is_skipped(tmp_path):
    venv = tmp_path / ".venv"
    venv.mkdir()
    (venv / "huge.py").write_text("line\n" * 600)
    assert size.file_sizes(tmp_path, 500) == []


def test_mode_roundtrip(tmp_path):
    assert mode.get_mode(tmp_path) == "scaffold"
    mode.set_mode("duck", tmp_path)
    assert mode.get_mode(tmp_path) == "duck"
    assert mode.is_read_only(tmp_path)
