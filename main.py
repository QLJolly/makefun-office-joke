#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off.

Writes one original office-life joke, exactly one sentence of 1-199
characters, to /output/entry.txt. The line is checked against the
bounty's gate before it is written, so a bad line fails loudly here
instead of scoring 0 with the sealed scorer.
"""

import os

LINE = "The office plant died during our work-life balance seminar, and HR listed it as the only employee who successfully set boundaries."

MIN_CHARS = 1
MAX_CHARS = 199


def validate(line):
    """Enforce the gate: 1-199 chars, non-blank, exactly one sentence."""
    if not line or line != line.strip():
        raise ValueError("line must be non-blank with no surrounding whitespace")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate is {MIN_CHARS}-{MAX_CHARS}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence ending in a period")
    return line


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
