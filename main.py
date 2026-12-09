#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun bounty entry.

Writes a single 187-character line describing one very particular
ginger cat to /output/entry.txt. Deterministic, no network, no input.
"""

import os

LINE = (
    "He is a ginger cat with a kinked tail who steals hair ties, "
    "hides them under the stove, and has a collection of 214 — "
    "I counted them all while he watched, unimpressed, guarding his hoard."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, gate is 1-200"
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
