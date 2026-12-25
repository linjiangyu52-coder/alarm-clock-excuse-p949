#!/usr/bin/env python3
"""Entry for the make.fun one-line alarm clock excuse competition.

Writes exactly one funny line (at most 160 characters), in the alarm
clock's own voice, to /output/entry.txt, falling back to ./entry.txt
when /output does not exist (local runs).
"""

import os
import sys

LINE = (
    "I rang at 6:30, you told the pillow 'five more minutes,' "
    "so I took five too — mine just lasted until your boss called."
)

MAX_CHARS = 160


def validate(line: str) -> str:
    """Return the line if it satisfies the competition gate, else raise."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def output_path() -> str:
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> int:
    line = validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"({len(line)} chars, written to {path})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
