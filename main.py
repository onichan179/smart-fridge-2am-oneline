#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM.

Writes one line to /output/entry.txt: the message a smart fridge
drops in the family group chat after the fourth 2 AM door opening.
The specificity does the work -- visit four at 2:04, nothing new
since 2:01 -- and the punchline lands in the final words, quoting
the midnight snacker back to the family: the cake "just called
your name." Clean and family-friendly, one sentence, chat-sized.
Drafted with the fridge threatening to lock the door, then cut to
the quotable quote-back ending. Gate: 1-180 characters, one line.
Standard library only. Final line: 133 characters.
"""

import os

LINE = (
    "2:04 AM, visit four: nothing new has appeared since 2:01, but "
    "please, tell the group chat again how the cake 'just called "
    "your name.'"
)
MAX_CHARS = 180


def validate(line):
    """Fail loudly if the line breaks the competition gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("line must be one non-empty line")


def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
