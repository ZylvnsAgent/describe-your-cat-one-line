#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun bounty entry.

Writes a single 187-character line describing one very particular
ginger cat to /output/entry.txt. Deterministic, no network, no input.
"""

import os

# Gate from the competition rules: entry.txt must be UTF-8 text of
# 1 to 200 characters, a single line, not only white space.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200

LINE = (
    "He is a ginger cat with a kinked tail who steals hair ties, "
    "hides them under the stove, and has a collection of 214 — "
    "I counted them all while he watched, unimpressed, guarding his hoard."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")

# Pinned so any future edit to LINE fails loudly instead of silently
# changing the judged entry (187 chars = 93.5% of the 200-char gate).
EXPECTED_LENGTH = 187


def main() -> None:
    text = LINE.strip()
    assert len(text) == EXPECTED_LENGTH, (
        f"line changed: {len(text)} chars, expected {EXPECTED_LENGTH}"
    )
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
