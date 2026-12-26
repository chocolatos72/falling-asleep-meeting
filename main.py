#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Falling Asleep in a Meeting.

Writes the excuse to entry.txt inside $MAKEFUN_OUTPUT_DIR,
or /output when that variable is not set.
"""

import os

# Caught dozing, the speaker blames the meeting itself: not
# asleep, just buffering while the same slide loaded for the
# ninth time. The tech metaphor keeps it clean and blurt-able.
# 92 characters, inside the 1-160 gate.
LINE = (
    "I wasn't asleep; I was buffering while the meeting "
    "loaded the same slide for the ninth time."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
