"""Rubric tests."""

from __future__ import annotations

import json

from harness.eval import rubric

PERFECT = {"directness": 10, "rhythm": 10, "trust": 10, "authenticity": 10, "density": 10}


def test_letter_grade():
    assert rubric.letter_grade(95) == "A"
    assert rubric.letter_grade(72) == "C"
    assert rubric.letter_grade(40) == "F"


def test_parse_grade():
    assert rubric.parse_grade("B") == 85
    assert rubric.parse_grade(88) == 88


def test_grade_output():
    result = rubric.grade_output("Draft", PERFECT)
    assert result["total"] == 50
    assert result["passes"] is True


def test_grade_output_rejects_missing_dimension():
    try:
        rubric.grade_output("Draft", {"directness": 5})
    except ValueError as exc:
        assert "missing dimensions" in str(exc)
        return
    raise AssertionError("missing dimension was accepted")


def test_aggregate_and_rank():
    low = dict(PERFECT)
    low["density"] = 1
    items = [rubric.grade_output("low", low), rubric.grade_output("high", PERFECT)]
    assert rubric.rank(items)[0]["text"] == "high"
    summary = rubric.aggregate(items)
    assert summary["count"] == 2
    assert summary["scores"]["density"] == 5.5


def test_chat_is_offline_by_default():
    assert rubric.chat("hello") == "[local] hello"


def test_run_from_json(tmp_path):
    path = tmp_path / "scores.json"
    path.write_text(json.dumps([{"text": "Draft", "scores": PERFECT}]))
    result = rubric.run(path)
    assert result["aggregate"]["grade"] == "A"
