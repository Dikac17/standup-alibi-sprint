#!/usr/bin/env python3
"""Standup Alibi Sprint (make.fun) — one-sentence excuse for missing standup.

Writes a single funny sentence to /output/entry.txt. Standard library only.
"""

import os
import sys

ENTRY_TEXT = (
    "I missed standup because my bathroom door handle came off while I was "
    "inside, and my flatmate thought my shouting was a podcast."
)

MAX_CHARS = 180


def main() -> int:
    text = ENTRY_TEXT.strip()
    if not text:
        print("entry text is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    # The gate wants exactly one sentence: a single terminal full stop and
    # no other sentence-ending punctuation inside the line.
    if text.count(".") != 1 or not text.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    # Read back and confirm the file holds exactly what was intended.
    with open("/output/entry.txt", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("verification failed: file content differs", file=sys.stderr)
        return 1
    print(f"wrote /output/entry.txt ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
