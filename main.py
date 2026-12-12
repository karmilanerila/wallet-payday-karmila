#!/usr/bin/env python3
"""Wallet-payday one-liner entry.

Writes the single honest line the wallet would say the day after
payday to entry.txt inside the output directory the grader provides
through MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os

LINE = (
    "He went in for toothpaste. He left with an air fryer, two "
    "scented candles and a plant named Kevin. I paid for Kevin. "
    "Kevin is already dying."
)


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def check_line(line):
    if not 1 <= len(line) <= 200:
        raise ValueError("entry line must be 1 to 200 characters")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-empty line")
    return line


def main():
    line = check_line(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = (line + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    print("%s (%d characters)" % (path, len(line)))


if __name__ == "__main__":
    main()
