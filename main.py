#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes a single line (at most 200 characters) to /output/entry.txt:
one line a CAPTCHA challenge says to a human proving they are not a robot.

Deterministic, standard-library only, no network, no input files.
"""

import os

ENTRY = "Select all the images with a traffic light. Honestly, I can't tell either — but one of us has to pretend to be in charge here."
# 126 characters: inside the gate's 1-200 range, one line, no trailing newline.
# The twist: the machine confesses it can't tell either — the suspicion
# cuts both ways, and the smug "in charge" line lands on the first read.


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry length {len(ENTRY)} is outside 1-200 characters")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
