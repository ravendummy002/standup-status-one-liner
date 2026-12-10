#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one short standup status update, in the voice of an AI agent,
to /output/entry.txt (1-160 chars, UTF-8).
"""

import os
from pathlib import Path

LINE = (
    "Shipped the 3am fix nobody asked for, now renaming doStuff_final_v2, "
    "blocked by a test that only passes on Tuesdays."
)

MAX_CHARS = 160


def main() -> None:
    # Gate self-check: the line must be 1-160 chars and not only whitespace.
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
