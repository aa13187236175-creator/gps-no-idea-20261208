"""The GPS Has No Idea Where You Are — make.fun entry.

This program writes exactly one joke: a single line spoken in the voice
of a GPS unit to a driver who is completely lost. The line is saved to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt), where the sealed
gate checks it is UTF-8 text of 1 to 200 characters.
"""

import os
from pathlib import Path

JOKE = (
    "Recalculating... and honestly, I'm lost too -- take the next left "
    "and let's both pretend that was the plan all along."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    text = JOKE.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"joke is {len(text)} chars, outside the 1-200 gate")
    target.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()
