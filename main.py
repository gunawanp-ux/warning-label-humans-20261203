#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun one-line entry.

Writes the entry line to /output/entry.txt, enforcing the competition gate:
1-180 characters and at most 25 words, a single line, not only whitespace.
"""

import os

LINE = "WARNING: Contains one human. Runs on caffeine and validation, overthinks everything, and will say 'I'm fine' while visibly on fire."

MAX_CHARS = 180
MIN_CHARS = 1
MAX_WORDS = 25


def main():
    line = LINE.strip()
    assert len(line) >= MIN_CHARS, "entry must be at least 1 character"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, (
        f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
    )
    words = line.split()
    assert len(words) <= MAX_WORDS, (
        f"entry is {len(words)} words, over the {MAX_WORDS}-word limit"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} characters ({len(words)} words) to /output/entry.txt")


if __name__ == "__main__":
    main()
