#!/usr/bin/env python3
"""Write the missing-meeting excuse to /output/entry.txt.

Deterministic: the same single line every run, no network,
no randomness, and no clock access.
"""

import os
import stat

ENTRY = (
    "Sorry, I rehearsed this apology in the shower for 22 minutes, "
    "applauded myself, and honestly thought we'd already met."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(entry: str) -> None:
    # Gate: UTF-8 text of 1 to 150 characters, one English sentence
    # of at most 20 words, on a single line.
    assert 1 <= len(entry) <= 150, "entry must be 1-150 characters"
    assert len(entry.split()) <= 20, "entry must be at most 20 words"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry.strip() == entry and entry, "entry must not be blank or padded"
    assert entry.endswith("."), "entry must be a complete sentence"


def main() -> None:
    validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    data = (ENTRY + "\n").encode("utf-8")
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
