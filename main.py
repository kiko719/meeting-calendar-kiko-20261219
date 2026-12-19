#!/usr/bin/env python3
"""Funniest excuse for missing a meeting: one sentence, fifteen words."""

import os

LINE = (
    "Sorry, my calendar reminded me so aggressively "
    "I assumed it had already attended for me."
)
MAX_WORDS = 20


def validate(line: str) -> int:
    """Return the word count after checking the one-sentence limits."""
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "single line only"
    assert line.endswith("."), "must end as a sentence"
    assert sum(line.count(mark) for mark in ".!?") == 1, "one sentence only"
    words = line.split()
    assert 1 <= len(words) <= MAX_WORDS, len(words)
    assert all(word.strip(",.") for word in words), "no empty words"
    return len(words)


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
