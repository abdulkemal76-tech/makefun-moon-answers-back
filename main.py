#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun entry.

Writes the Moon's one-line comeback to /output/entry.txt.
Python 3.13, standard library only.
"""

import os

LINE = (
    "I heard your 2 a.m. promise to quit smoking, Dave. "
    "That was 2019. You're still out here, Dave. "
    "I can see the lighter from up here."
)


def main() -> None:
    line = LINE.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if any(ord(ch) < 32 for ch in line):
        raise SystemExit("entry line must be a single line of text")
    if len(line) > 240:
        raise SystemExit(f"entry line is {len(line)} chars, over the 240 limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Round-trip check: what the grader reads must be exactly the line.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != line + "\n":
        raise SystemExit("round-trip mismatch in /output/entry.txt")
    print(f"wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
