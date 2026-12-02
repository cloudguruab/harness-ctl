"""Rubric scoring and ranking.

The names match modsysML: `letter_grade`, `parse_grade`, `chat`, `grade_output`,
`aggregate`, and `rank`. The implementation is deterministic and offline.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from harness.providers.llm import BaseLLM, LocalLLM

DIMENSIONS = ("directness", "rhythm", "trust", "authenticity", "density")
THRESHOLD = 35
MAX_PER_DIMENSION = 10


@dataclass(frozen=True)
class Score:
    directness: int
    rhythm: int
    trust: int
    authenticity: int
    density: int

    def total(self) -> int:
        return sum(asdict(self).values())

    def to_dict(self) -> dict[str, int]:
        return asdict(self)


def letter_grade(score: float) -> str:
    """Map a 0-100 score to a letter."""
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def parse_grade(value: str | int | float) -> float:
    """Accept a letter, a number, or a percentage string."""
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).strip().upper().rstrip("%")
    letters = {"A": 95.0, "B": 85.0, "C": 75.0, "D": 65.0, "F": 50.0}
    if text in letters:
        return letters[text]
    try:
        return float(text)
    except ValueError as exc:
        raise ValueError(f"cannot parse grade: {value!r}") from exc


def chat(prompt: str, client: BaseLLM | None = None) -> str:
    """Send a prompt through the configured client."""
    return (client or LocalLLM()).call_api(prompt)


def grade_output(text: str, scores: dict[str, int]) -> dict[str, Any]:
    """Validate dimension scores and attach a total and letter grade."""
    missing = [name for name in DIMENSIONS if name not in scores]
    if missing:
        raise ValueError(f"missing dimensions: {', '.join(missing)}")
    clean: dict[str, int] = {}
    for name in DIMENSIONS:
        value = int(scores[name])
        if not 1 <= value <= MAX_PER_DIMENSION:
            raise ValueError(f"{name} must be between 1 and {MAX_PER_DIMENSION}")
        clean[name] = value
    total = sum(clean.values())
    return {
        "text": text,
        "scores": clean,
        "total": total,
        "percent": round(total / (MAX_PER_DIMENSION * len(DIMENSIONS)) * 100, 1),
        "grade": letter_grade(total / (MAX_PER_DIMENSION * len(DIMENSIONS)) * 100),
        "passes": total >= THRESHOLD,
    }


def aggregate(items: list[dict[str, Any]]) -> dict[str, Any]:
    """Average scored items by dimension."""
    if not items:
        return {"count": 0, "scores": {}, "total": 0, "grade": "F"}
    totals = {name: 0 for name in DIMENSIONS}
    for item in items:
        scores = item["scores"]
        for name in DIMENSIONS:
            totals[name] += int(scores[name])
    averaged = {name: round(totals[name] / len(items), 1) for name in DIMENSIONS}
    total = round(sum(averaged.values()), 1)
    percent = total / (MAX_PER_DIMENSION * len(DIMENSIONS)) * 100
    return {
        "count": len(items),
        "scores": averaged,
        "total": total,
        "grade": letter_grade(percent),
    }


def rank(items: list[dict[str, Any]], key: str = "total") -> list[dict[str, Any]]:
    """Sort scored items from highest to lowest."""
    return sorted(items, key=lambda item: item.get(key, 0), reverse=True)


def run(input_path: str | Path) -> dict[str, Any]:
    """Load a JSON collection, grade it, aggregate it, and rank it."""
    path = Path(input_path)
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, list):
        raise ValueError("input must be a JSON list of {text, scores} objects")
    graded = [grade_output(item["text"], item["scores"]) for item in payload]
    return {"items": rank(graded), "aggregate": aggregate(graded)}
