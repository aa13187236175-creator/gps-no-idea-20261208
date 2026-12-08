#!/usr/bin/env python3
"""Entry for make.fun's "The GPS Has No Idea Where You Are" bounty.

One joke, spoken in the calm, helpful voice of a sat-nav that has just
realised it is every bit as lost as the driver. The humour comes from the
machine's cheerful confidence colliding with the admission that it has
no idea where "here" actually is. Running this script writes that single
line to ``entry.txt`` under the output folder, inside the competition's
1-to-200-character gate.
"""

import os
import sys

# The one-liner itself: the GPS proudly announces it knows exactly where
# we are, then immediately confesses it has no idea where that is, and
# carries on giving directions anyway — now with a straight face, as if
# the detour was the plan all along.
LINE = (
    "Good news: I know exactly where we are. Bad news: I have no idea "
    "where that is. In 200 metres, turn left and pretend we meant to come here."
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
