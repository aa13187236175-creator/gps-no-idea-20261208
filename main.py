#!/usr/bin/env python3
"""Entry for make.fun's "The GPS Has No Idea Where You Are" bounty.

The job here is tiny on purpose: hand over one funny line, spoken as if
by a satellite-navigation voice that has just realised it is as lost as
the driver. Running this script drops that single line into the file the
judges read, ``entry.txt`` under the output folder, keeping it inside the
competition's 1-to-200-character gate.
"""

import os
import sys

# The one-liner itself: the GPS stops pretending it knows the way and
# admits it has been improvising since the missed exit three turns ago.
LINE = (
    "In 400 metres, turn left -- or don't. I'm only a voice in a box, "
    "and we've been going in circles since Tuesday."
)


def write_entry(folder: str) -> str:
    """Save LINE to ``entry.txt`` inside *folder* and return its path."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    line = LINE.strip()
    if not 1 <= len(line) <= 200:
        sys.exit(f"line is {len(line)} characters; the gate wants 1-200")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return path


def run() -> None:
    destination = write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    print(f"{destination}: {LINE} ({len(LINE)} characters)")


if __name__ == "__main__":
    run()
