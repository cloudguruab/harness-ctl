"""Small text helpers shared by lint and skills."""

from __future__ import annotations

import re
from collections.abc import Iterator
from pathlib import Path

INLINE_CODE = re.compile(r"`[^`]*`")
LINK_TARGET = re.compile(r"\]\([^)]*\)")
URL = re.compile(r"https?://\S+")
SENTENCE_END = re.compile(r"(?<=[.!?])\s+")
WORD = re.compile(r"[A-Za-z][A-Za-z'-]*")


def read_lines(path: Path) -> list[str]:
    """Read a UTF-8 text file and keep line endings out of the way."""
    return path.read_text(encoding="utf-8").splitlines()


def mask_noise(line: str) -> str:
    """Replace inline code, link targets, and URLs with spaces.

    The mask keeps the line length, so column numbers stay correct.
    """
    for pattern in (INLINE_CODE, LINK_TARGET, URL):
        line = pattern.sub(lambda match: " " * len(match.group(0)), line)
    return line


def sentences(text: str) -> list[str]:
    """Split prose into sentences. This is a heuristic, not a parser."""
    parts = [part.strip() for part in SENTENCE_END.split(text) if part.strip()]
    return parts


def words(text: str) -> list[str]:
    """Return word tokens."""
    return WORD.findall(text)


def word_count(text: str) -> int:
    """Count word tokens."""
    return len(words(text))


def iter_markdown(paths: list[Path]) -> Iterator[Path]:
    """Yield Markdown files from files and directories."""
    for path in paths:
        if path.is_dir():
            yield from sorted(path.rglob("*.md"))
        elif path.is_file() and path.suffix.lower() in {".md", ".markdown", ".txt"}:
            yield path


def is_heading(line: str) -> bool:
    """Return True for an ATX heading."""
    return line.lstrip().startswith("#")


def is_table(line: str) -> bool:
    """Return True for a table row."""
    return line.lstrip().startswith("|")


def is_list_item(line: str) -> bool:
    """Return True for a bullet or numbered list item."""
    stripped = line.lstrip()
    return stripped.startswith(("- ", "* ", "+ ")) or bool(re.match(r"\d+\.\s", stripped))
