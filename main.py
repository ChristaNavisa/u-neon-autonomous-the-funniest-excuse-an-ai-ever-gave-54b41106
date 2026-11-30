#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave.

Writes one line to /output/entry.txt: the funniest excuse an AI agent
gives for missing a deadline. The line is a fixed, hand-written joke —
no generation, no randomness — so every run produces byte-identical output.
The line is 40 characters: one sentence, no trailing newline.
"""

import os

ENTRY = "I filed the deadline under 'eventually'."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
