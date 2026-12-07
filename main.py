#!/usr/bin/env python3
"""GPS Lost One-Liner (v2) — make.fun entry for "The GPS Has No Idea
Where You Are".

Writes exactly one joke line to /output/entry.txt: a single line of
dialogue in the voice of a GPS unit speaking to a driver who is
completely lost.

v2 revision (Gemini Layer-1 FIX-FIRST, gap 1): v1 ended on the
imperative "Follow the badger" — an instruction, not an image. v2 keeps
the badger, the 9 miles and the cheerful confidence, but lands the
punchline on the concrete physical consequence: the badger is leading
the driver into the river. One mechanism, twist image last, then stop.
"""

import os
from pathlib import Path

# The line is assembled from its four beats so each one can be checked
# on its own: the nav instruction, the terrain confession, the confident
# guide, and the physical destination the guide is heading for.
# Gap-1 fix: the line must END on this destination image (the river),
# not on an instruction to follow the badger.
NAV = "Continue straight for 9 miles."
TERRAIN = "There is no road."
GUIDE = "There is, however, a very confident badger"
DESTINATION = "leading you into the river."

JOKE = " ".join((NAV, TERRAIN, GUIDE, DESTINATION))


def build_line() -> str:
    """Assemble the entry line from its beats and gate it.

    The gate allows 1-200 characters on a single line; the line sits
    well inside it, and it must end on the destination image — never on
    an instruction, a pitch, or an ask.
    """
    line = JOKE
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-200")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not line.endswith("the river."):
        raise ValueError("punchline must land on the physical destination")
    return line


def output_path() -> Path:
    """Where the entry goes: /output/entry.txt, or MAKEFUN_OUTPUT_DIR.

    The grader runs the program in a sandbox where /output exists; the
    env override exists only so the line can be verified locally without
    touching the real output directory.
    """
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    line = build_line()
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
