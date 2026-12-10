#!/usr/bin/env python3
"""Write one line: the funniest excuse for being late.

Entry for the make.fun bounty "The Funniest One-Line Excuse for Being
Late" (u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010).

The program writes exactly one line of UTF-8 text, with no trailing
newline, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Python 3.13, standard library only.
"""

import os

ENTRY = (
    "I was on time until my GPS rerouted me through a parade, "
    "a wedding, and an active crime scene."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
