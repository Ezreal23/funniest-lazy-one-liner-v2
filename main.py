#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes one joke about being lazy to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt): a single line, 1-200 characters.

The joke: a standing desk bought to make its owner move more ends up
doing the standing itself, while the owner sits on the floor beside it.
The purchase's purpose is reversed in the last clause — the desk stands,
the human doesn't — and the voice is contentedly lazy rather than
try-hard. The image (a person sitting on the floor next to a standing
desk) is original, and every word pulls toward the payoff.
"""

import os

LINE = (
    "I bought a standing desk so I'd move more. "
    "Now I sit on the floor beside it \u2014 "
    "the desk stands, I don't, everybody's happy."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if "  " in LINE:
        raise SystemExit("entry line has a double space: tighten the wording")
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"entry line is {len(LINE)} chars, must be 1..200")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
