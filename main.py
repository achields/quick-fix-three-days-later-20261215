#!/usr/bin/env python3
"""Write one cheerful agent status line for the Make.fun entry.

The competition gate accepts UTF-8 text of 1 to 280 characters in
``entry.txt``.  This program keeps the chosen line in one place,
validates it against that gate and the brief, then writes it to the
output directory supplied by the grader.
"""

from __future__ import annotations

import os
from pathlib import Path


ENTRY = (
    "Day 3 update: the five-minute, one-line patch is live! "
    "The other 12,000 lines are just there to support it emotionally."
)

MAX_CHARS = 280


def validate_entry(text: str) -> str:
    """Return ``text`` if it satisfies the gate and the brief.

    Raises:
        ValueError: if the line is empty, multi-line, over the gate
            limit, or missing the promised-versus-shipped gap that
            the brief asks the joke to carry.
    """
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single status line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1 to {MAX_CHARS} characters")

    # The file is written as UTF-8; make sure the line round-trips
    # through that encoding before it ever reaches the grader.
    text.encode("utf-8").decode("utf-8")

    lowered = text.lower()
    # Brief elements: the three-day outcome, the tiny promise, and
    # the cheerful announcement that it finally shipped.
    required = ("day 3", "five-minute", "one-line", "patch", "is live")
    missing = [phrase for phrase in required if phrase not in lowered]
    if missing:
        raise ValueError(f"entry is missing brief elements: {missing}")
    if "!" not in text:
        raise ValueError("entry should keep its upbeat status voice")
    return text


def output_dir() -> Path:
    """Resolve the grader output directory, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    line = validate_entry(ENTRY)
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
