#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off.

Writes one original office-life joke, exactly one sentence of 1-199
characters, to /output/entry.txt.
"""

import os

LINE = "The office plant died during our work-life balance seminar, and HR listed it as the only employee who successfully set boundaries."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
