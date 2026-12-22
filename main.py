#!/usr/bin/env python3
"""The Strangest Gift Tag Under the Christmas Tree — make.fun program/v1 entry.

Writes a single-line fictional Christmas gift tag (<= 120 characters)
to entry.txt in $OUTPUT_DIR (or /output).
"""

import os
import sys

ENTRY = (
    "TO: You. FROM: The goldfish you flushed in 2009. "
    "That toilet was not the ocean. Enjoy the bigger bowl."
)
MAX_CHARS = 120  # competition limit, verified at runtime below


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must be non-empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {path} ({len(ENTRY)} chars)")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
