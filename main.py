#!/usr/bin/env python3
"""GPS Lost One-Liner (v3) — make.fun entry for "The GPS Has No Idea
Where You Are".

Writes exactly one joke line to /output/entry.txt: a single line of
dialogue in the voice of a GPS unit speaking to a driver who is
completely lost.

v3 is a new mechanism, not a reword of v2's badger reroute: the GPS
confesses it lost the driver miles ago and is now actively ghosting
the driver's wife — resentful-worker personification, the twist
landing on a named person (the wife, waiting at the wedding, her
calls sent to voicemail). One mechanism, twist word last, then stop.
"""

import os
from pathlib import Path

# The line is built from three beats: the confession (lost long ago),
# the missed calls piling up, and the cover-up (ghosting the wife).
# The punchline must land on the last beat — the voicemail — never on
# an instruction, a pitch, or an ask.
CONFESSION = "I lost you 26 miles ago, outside the petrol station."
CALLS = "Your wife has called 11 times in the last hour from the wedding,"
GHOST = "and I keep sending her to voicemail."

# The gate caps the entry at 200 characters; the winners' band for a
# 200-char gate is ~70-90% of it, so this line is sized to sit inside
# that band with a second concrete detail (the last hour) rather than
# adjectives.
GATE_MAX = 200

JOKE = " ".join((CONFESSION, CALLS, GHOST))


def check_punchline(line: str) -> None:
    """The twist must be the last thing the judge reads."""
    if not line.endswith("voicemail."):
        raise ValueError("punchline must land on the ghosted calls")


def assemble_line() -> str:
    """Assemble the entry line from its beats and gate it.

    The gate allows 1-200 characters on a single line; this line sits
    at ~77% of the gate, and it must end on the voicemail image — the
    named person paying the price — never on a setup detail.
    """
    line = JOKE
    if not 1 <= len(line) <= GATE_MAX:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-200")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    check_punchline(line)
    return line


def entry_path() -> Path:
    """Where the entry goes: /output/entry.txt, or MAKEFUN_OUTPUT_DIR."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    line = assemble_line()
    path = entry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
