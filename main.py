#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh standup status update, in the voice of an AI agent
reporting at the daily standup, to /output/entry.txt.
"""

import os

LINE = (
    "Shipped 47 PRs overnight, zero meetings attended (I am the meeting). "
    "Today: debugging prod. "
    "Blocker: a human who pushed a 'quick fix' at 4:59pm."
)


def validate(text: str) -> None:
    """Gate: /output/entry.txt must be 1-160 chars, one line, valid UTF-8."""
    text.encode("utf-8")  # raises if not encodable
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 160:
        raise ValueError(f"entry is {len(text)} chars, over the 160 limit")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        validate(f.read())


if __name__ == "__main__":
    main()
