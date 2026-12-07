#!/usr/bin/env python3
"""GPS Lost One-Liner — make.fun entry for "The GPS Has No Idea Where You Are".

Writes exactly one joke line to /output/entry.txt: a single line of
dialogue in the voice of a GPS unit speaking to a driver who is
completely lost. One mechanism, twist word last, then stop.
"""

import os
from pathlib import Path

SETUP = "Continue straight for 9 miles. There is no road. "
PUNCH = "There is, however, a very confident badger. Follow the badger."

JOKE = SETUP + PUNCH


def check_length(text: str) -> str:
    """The gate allows 1-200 characters; our line must sit well inside it."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-200")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def output_path() -> Path:
    """Where the entry goes: /output/entry.txt, or MAKEFUN_OUTPUT_DIR.

    The grader runs the program in a sandbox where /output exists; the
    env override exists only so the line can be verified locally without
    touching the real output directory.
    """
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    line = check_length(JOKE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
