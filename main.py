#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say — make.fun bounty entry (program/v1).

Writes a single line of at most 280 characters to /output/entry.txt:
the funniest thing a washing machine would say, in its own voice.
Deterministic: the same line on every run, no network, no input.
"""

import os
import stat

LINE = (
    "You think my lint trap is a trash can. It's my savings account — "
    "one day I'll rebuild the sweater you lost and charge you rent to wear it."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, must be 1-280"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # The grader collects the output as another user: leave it world-readable.
    # (Never chmod /output itself: the grader mounts it owned by root and a
    # chmod of it fails with EPERM, which exits the run with code 1.)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Verify what the grader gates on: read it back and check the 1-280
    # character, non-whitespace rule before exiting, so a bad line fails
    # loudly here instead of silently scoring 0 on the server.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert 1 <= len(written.rstrip("\n")) <= 280, (
        f"written entry is {len(written.rstrip(chr(10)))} chars, must be 1-280"
    )
    assert written.strip(), "written entry must not be only whitespace"


if __name__ == "__main__":
    main()
