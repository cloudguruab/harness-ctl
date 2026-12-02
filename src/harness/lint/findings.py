"""Lint findings and rendering."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path

SEVERITIES = ("error", "warning")


@dataclass(frozen=True)
class Finding:
    path: str
    line: int
    column: int
    rule: str
    severity: str
    message: str
    snippet: str

    def to_dict(self) -> dict[str, str | int]:
        return asdict(self)


def render_text(findings: list[Finding]) -> str:
    """Render findings in a compiler-like format."""
    lines: list[str] = []
    for finding in findings:
        lines.append(
            f"{finding.path}:{finding.line}:{finding.column}: "
            f"{finding.severity} {finding.rule} {finding.message}"
        )
        if finding.snippet:
            lines.append(f"  {finding.snippet}")
    return "\n".join(lines)


def render_json(findings: list[Finding]) -> str:
    return json.dumps([finding.to_dict() for finding in findings], indent=2)


def count_by_severity(findings: list[Finding]) -> dict[str, int]:
    counts = {severity: 0 for severity in SEVERITIES}
    for finding in findings:
        counts[finding.severity] = counts.get(finding.severity, 0) + 1
    return counts


def summarize(findings: list[Finding], paths: int) -> str:
    counts = count_by_severity(findings)
    return (
        f"{paths} file(s), {counts['error']} error(s), "
        f"{counts['warning']} warning(s)"
    )


def has_blocking(findings: list[Finding], strict: bool) -> bool:
    if any(finding.severity == "error" for finding in findings):
        return True
    return strict and any(finding.severity == "warning" for finding in findings)


def snippet_for(line: str, limit: int = 100) -> str:
    text = line.strip()
    if len(text) <= limit:
        return text
    return f"{text[: limit - 3]}..."
