"""CLI smoke tests."""

from __future__ import annotations

import pytest

from harness import cli


def test_version(capsys):
    with pytest.raises(SystemExit) as exc:
        cli.main(["--version"])
    assert exc.value.code == 0
    assert "harness" in capsys.readouterr().out


def test_lint_clean_file(tmp_path, capsys):
    path = tmp_path / "clean.md"
    path.write_text("We use the client.\n")
    assert cli.main(["lint", str(path)]) == 0
    assert "0 error(s)" in capsys.readouterr().out


def test_lint_bad_file(tmp_path, capsys):
    path = tmp_path / "bad.md"
    path.write_text("We utilize the client.\n")
    assert cli.main(["lint", str(path)]) == 1
    assert "ste.banned-word" in capsys.readouterr().out


def test_guard_mode_roundtrip(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    assert cli.main(["guard", "mode", "duck"]) == 0
    assert cli.main(["guard", "mode", "--check"]) == 0
    assert capsys.readouterr().out.strip().endswith("duck")
