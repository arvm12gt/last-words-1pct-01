#!/usr/bin/env python3
"""Last Words at One Percent.

Writes the single line a phone battery says at 1% before the screen
goes black, to /output/entry.txt. Deterministic: the same line on
every run, no input, no randomness, no network.
"""

import os

# The battery's last words: first-person battery voice, second-person
# accusation, one specific number/instant, one specific thing the owner
# just did. A single sentence, a single line.
LINE = (
    "You spent my last 1% watching a man unbox the charger you already "
    "own \u2014 I hope his video was worth your 7 a.m. alarm."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Enforce the sealed gate locally: 1-200 chars, one line, not blank."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no leading/trailing whitespace")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} chars, over the 200-char cap")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write exactly the line: no trailing newline, no label, no caption.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
