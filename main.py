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


def main() -> None:
    text = LINE.strip()
    assert GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS, (
        f"line is {len(text)} chars, gate is "
        f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
    )
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
