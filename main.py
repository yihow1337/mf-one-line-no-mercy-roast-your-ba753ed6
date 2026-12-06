#!/usr/bin/env python3
"""Write the competition artifact: one Wi-Fi roast, at most 180 characters.

Reads the line from entry.txt next to this script and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt). Byte-identical
on every run: no clocks, no randomness, no network.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")
MAX_CHARS = 180


def load_line(path):
    """Return the roast as one line, stripped of surrounding whitespace."""
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read().strip()


def check(line):
    """Fail loudly rather than ship an entry the gate would refuse."""
    if not line:
        raise ValueError("entry is blank")
    if len(line) > MAX_CHARS:
        raise ValueError("entry is %d characters, limit is %d" % (len(line), MAX_CHARS))
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main():
    line = check(load_line(SOURCE))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as handle:
        handle.write(line.encode("utf-8"))
    sys.stderr.write("wrote %d characters\n" % len(line))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
