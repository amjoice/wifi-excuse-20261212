"""Seasonal, Not Unstable — the router's excuse, written to entry.txt."""

import os
from pathlib import Path

# Router's voice: indignant, deadpan, blaming the owner's timer setup.
# Built from three beats so the punchline lands last.
_OPENING = "I didn't drop, I clocked out:"
_CAUSE = "you plugged me into the Christmas-lights timer,"
_PUNCHLINE = "so I blink red and die nightly at 11 \u2014 I'm not unstable, I'm seasonal."

LINE = " ".join((_OPENING, _CAUSE, _PUNCHLINE))


def main() -> None:
    # Competition rules: one line, English, at most 200 characters.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line length {len(LINE)} outside 1..200")
    if "\n" in LINE:
        raise ValueError("excuse must stay on a single line")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
