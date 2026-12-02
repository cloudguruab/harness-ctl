"""Lint engine tests."""

from __future__ import annotations

import json

from harness.lint import engine, findings, profiles


def lint_text(text: str, profile: str = "all", name: str = "sample.md"):
    from pathlib import Path

    return engine.lint_text(Path(name), text, profiles.load(profile))


def test_flags_banned_word():
    result = [
        item for item in lint_text("We utilize the client.") if item.rule == "ste.banned-word"
    ]
    assert result
    assert result[0].severity == "error"
    assert result[0].line == 1


def test_clean_sentence_has_no_findings():
    result = lint_text("We use the client.")
    assert result == []


def test_code_fence_is_skipped():
    result = lint_text("```python\nutilize the client\n```\n")
    assert result == []


def test_frontmatter_is_skipped():
    text = "---\nname: utilize\ndescription: Leverage the client.\n---\n\nWe use it."
    result = lint_text(text)
    assert result == []


def test_inline_code_is_masked():
    result = lint_text("Call `utilize` now.")
    assert [item.rule for item in result] == []


def test_em_dash_is_reported():
    result = [item for item in lint_text("This works—and it fails.") if item.rule == "slop.em-dash"]
    assert result
    assert result[0].severity == "warning"


def test_long_sentence_is_reported():
    words = " ".join(["word"] * 30)
    result = [item for item in lint_text(f"{words}.") if item.rule == "ste.sentence-length"]
    assert result


def test_contraction_is_reported():
    result = [item for item in lint_text("We don't use it.") if item.rule == "ste.contraction"]
    assert result


def test_procedure_list_is_not_a_paragraph():
    lines = "\n".join(f"{index}. Do the next small step now." for index in range(1, 12))
    result = lint_text(lines, profile="ste")
    assert [item.rule for item in result if item.rule == "ste.paragraph-length"] == []


def test_dangling_conjunction_is_reported():
    text = "We use the client.\n\nAnd we run the tests."
    result = [item for item in lint_text(text) if item.rule == "ste.dangling-conjunction"]
    assert result


def test_profiles():
    assert len(profiles.load("all")) == len(profiles.load("ste")) + len(profiles.load("slop"))


def test_json_render():
    result = lint_text("We utilize the client.")
    payload = json.loads(findings.render_json(result))
    assert payload[0]["rule"] == "ste.banned-word"


def test_strict_blocks_warnings():
    result = lint_text("This works—and it fails.", profile="slop")
    assert not findings.has_blocking(result, strict=False)
    assert findings.has_blocking(result, strict=True)
