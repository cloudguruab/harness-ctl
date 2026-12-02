"""The lint engine.

The engine is deliberately small. Rules live in `data/*.yaml`; this module
parses Markdown into lines, groups paragraphs, and applies each rule type.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from harness.lint import findings as out
from harness.text import (
    is_heading,
    is_list_item,
    is_table,
    mask_noise,
    sentences,
    word_count,
    words,
)

PASSIVE = re.compile(
    r"\b(?:am|is|are|was|were|be|been|being)\s+(?:\w+ly\s+)?\w+(?:ed|en)\b",
    re.IGNORECASE,
)
COLUMN_LIMIT = 5


@dataclass
class Line:
    number: int
    raw: str
    clean: str
    kind: str


def parse(text: str) -> list[Line]:
    """Split Markdown into typed lines, skipping frontmatter and code fences."""
    raw_lines = text.splitlines()
    lines: list[Line] = []
    in_fence = False
    in_frontmatter = False
    fence = re.compile(r"^\s*(```|~~~)")

    for number, raw in enumerate(raw_lines, start=1):
        if number == 1 and raw.strip() == "---":
            in_frontmatter = True
            lines.append(Line(number, raw, "", "meta"))
            continue
        if in_frontmatter:
            lines.append(Line(number, raw, "", "meta"))
            if raw.strip() == "---":
                in_frontmatter = False
            continue
        if fence.match(raw):
            in_fence = not in_fence
            lines.append(Line(number, raw, "", "code"))
            continue
        if in_fence:
            lines.append(Line(number, raw, "", "code"))
            continue
        clean = mask_noise(raw)
        if not raw.strip():
            kind = "blank"
        elif is_heading(raw):
            kind = "heading"
        elif is_table(raw):
            kind = "table"
        elif is_list_item(raw):
            kind = "list"
        elif raw.startswith("    ") or raw.startswith("\t"):
            kind = "code"
        else:
            kind = "prose"
        lines.append(Line(number, raw, clean, kind))
    return lines


def _word_pattern(term: str) -> re.Pattern[str]:
    return re.compile(rf"(?<![\w-]){re.escape(term)}(?![\w-])", re.IGNORECASE)


def _add(
    results: list[out.Finding],
    path: Path,
    line: Line,
    rule: dict[str, Any],
    column: int,
    message: str,
) -> None:
    results.append(
        out.Finding(
            path=str(path),
            line=line.number,
            column=max(1, column),
            rule=rule["id"],
            severity=rule["severity"],
            message=message,
            snippet=out.snippet_for(line.raw),
        )
    )


def _phrase(path: Path, lines: list[Line], rule: dict[str, Any]) -> list[out.Finding]:
    results: list[out.Finding] = []
    patterns = [(_word_pattern(term), term) for term in rule.get("terms", [])]
    for line in lines:
        if line.kind in {"code", "meta", "blank", "table"}:
            continue
        hits = 0
        for pattern, term in patterns:
            for match in pattern.finditer(line.clean):
                _add(
                    results,
                    path,
                    line,
                    rule,
                    match.start() + 1,
                    rule.get("message", 'Avoid "{term}".').format(term=term),
                )
                hits += 1
                if hits >= COLUMN_LIMIT:
                    break
            if hits >= COLUMN_LIMIT:
                break
    return results


def _regex(path: Path, lines: list[Line], rule: dict[str, Any]) -> list[out.Finding]:
    pattern = re.compile(rule["pattern"], re.IGNORECASE)
    allow = {value.lower() for value in rule.get("allow", [])}
    results: list[out.Finding] = []
    for line in lines:
        if line.kind in {"code", "meta", "blank", "table"}:
            continue
        hits = 0
        for match in pattern.finditer(line.clean):
            if match.group(0).lower() in allow:
                continue
            _add(results, path, line, rule, match.start() + 1, rule["message"])
            hits += 1
            if hits >= COLUMN_LIMIT:
                break
    return results


def _chars(path: Path, lines: list[Line], rule: dict[str, Any]) -> list[out.Finding]:
    results: list[out.Finding] = []
    for line in lines:
        if line.kind in {"code", "meta", "blank", "table"}:
            continue
        for char in rule.get("chars", []):
            index = line.clean.find(char)
            if index >= 0:
                _add(results, path, line, rule, index + 1, rule["message"])
    return results


def _sentence_length(path: Path, lines: list[Line], rule: dict[str, Any]) -> list[out.Finding]:
    maximum = int(rule.get("max", 25))
    results: list[out.Finding] = []
    for line in lines:
        if line.kind not in {"prose", "list"}:
            continue
        for sentence in sentences(line.clean):
            count = word_count(sentence)
            if count > maximum:
                _add(
                    results,
                    path,
                    line,
                    rule,
                    line.clean.find(sentence) + 1,
                    rule["message"].format(count=count, max=maximum),
                )
    return results


def _paragraphs(lines: list[Line], kinds: set[str] | None = None) -> list[list[Line]]:
    """Group consecutive prose lines. Lists stay out unless a caller asks for them.

    A procedure list is not a paragraph. Counting its steps as sentences
    flags every skill workflow.
    """
    wanted = kinds or {"prose"}
    groups: list[list[Line]] = []
    current: list[Line] = []
    for line in lines:
        if line.kind in wanted:
            current.append(line)
        elif current:
            groups.append(current)
            current = []
    if current:
        groups.append(current)
    return groups


def _paragraph_sentences(path: Path, lines: list[Line], rule: dict[str, Any]) -> list[out.Finding]:
    maximum = int(rule.get("max", 6))
    results: list[out.Finding] = []
    for group in _paragraphs(lines):
        count = sum(len(sentences(line.clean)) for line in group)
        if count > maximum:
            _add(
                results,
                path,
                group[0],
                rule,
                max(1, len(group[0].raw) - len(group[0].raw.lstrip()) + 1),
                rule["message"].format(count=count, max=maximum),
            )
    return results


def _passive(path: Path, lines: list[Line], rule: dict[str, Any]) -> list[out.Finding]:
    results: list[out.Finding] = []
    for line in lines:
        if line.kind not in {"prose", "list"}:
            continue
        for hits, match in enumerate(PASSIVE.finditer(line.clean), start=1):
            _add(results, path, line, rule, match.start() + 1, rule["message"])
            if hits >= COLUMN_LIMIT:
                break
    return results


def _sentence_start(path: Path, lines: list[Line], rule: dict[str, Any]) -> list[out.Finding]:
    terms = {term.lower() for term in rule.get("terms", [])}
    results: list[out.Finding] = []
    for line in lines:
        if line.kind not in {"prose", "list"}:
            continue
        for sentence in sentences(line.clean):
            tokens = words(sentence)
            if tokens and tokens[0].lower() in terms:
                _add(
                    results,
                    path,
                    line,
                    rule,
                    line.clean.find(sentence) + 1,
                    rule["message"].format(word=tokens[0]),
                )
    return results


def _paragraph_start(path: Path, lines: list[Line], rule: dict[str, Any]) -> list[out.Finding]:
    terms = {term.lower() for term in rule.get("terms", [])}
    results: list[out.Finding] = []
    for group in _paragraphs(lines):
        tokens = words(group[0].clean)
        if tokens and tokens[0].lower() in terms:
            _add(
                results,
                path,
                group[0],
                rule,
                max(1, len(group[0].raw) - len(group[0].raw.lstrip()) + 1),
                rule["message"].format(word=tokens[0]),
            )
    return results


def _triple(path: Path, lines: list[Line], rule: dict[str, Any]) -> list[out.Finding]:
    results: list[out.Finding] = []
    for group in _paragraphs(lines):
        counts: list[tuple[int, int, str]] = []
        for line in group:
            for sentence in sentences(line.clean):
                counts.append((word_count(sentence), line.number, sentence))
        for index in range(len(counts) - 2):
            window = counts[index : index + 3]
            sizes = [item[0] for item in window]
            if min(sizes) >= 4 and max(sizes) - min(sizes) <= 2:
                _, number, sentence = window[0]
                line = next(item for item in group if item.number == number)
                _add(
                    results,
                    path,
                    line,
                    rule,
                    line.clean.find(sentence) + 1,
                    rule["message"],
                )
                break
    return results


HANDLERS = {
    "phrase": _phrase,
    "regex": _regex,
    "chars": _chars,
    "sentence_length": _sentence_length,
    "paragraph_sentences": _paragraph_sentences,
    "passive": _passive,
    "sentence_start": _sentence_start,
    "paragraph_start": _paragraph_start,
    "triple": _triple,
}


def lint_text(path: Path, text: str, rules: list[dict[str, Any]]) -> list[out.Finding]:
    """Lint one document."""
    lines = parse(text)
    results: list[out.Finding] = []
    for rule in rules:
        handler = HANDLERS.get(rule["type"])
        if handler is None:
            raise ValueError(f"unknown rule type {rule['type']!r} in {rule['id']}")
        results.extend(handler(path, lines, rule))
    return results


def lint_file(path: Path, rules: list[dict[str, Any]]) -> list[out.Finding]:
    return lint_text(path, path.read_text(encoding="utf-8"), rules)
