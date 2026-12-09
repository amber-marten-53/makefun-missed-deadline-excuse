#!/usr/bin/env python3
"""Write the make.fun "Best Excuse Wins" entry to /output/entry.txt.

Gate: one UTF-8 text, 1 to 140 characters, not only white space.
"""

import os
import sys

EXCUSE = (
    "I missed the deadline because my smoke detector chirped once at 3 a.m., "
    "and I've been standing on a chair ever since."
)

LIMIT = 140
OUTPUT_NAME = "entry.txt"


def flatten(text):
    """Collapse the excuse to a single line of plain spaces."""
    return " ".join(text.split())


def fit(text):
    """Return the entry as one line, or raise if the gate would refuse it."""
    flat = flatten(text)
    if not flat:
        raise ValueError("empty entry")
    if len(flat) > LIMIT:
        raise ValueError("%d characters, over %d" % (len(flat), LIMIT))
    if ". " in flat or not flat.endswith("."):
        raise ValueError("not a single sentence")
    return flat


def main():
    try:
        line = fit(EXCUSE)
    except ValueError as why:
        sys.stderr.write("bad entry: %s\n" % why)
        return 1

    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, OUTPUT_NAME)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    print("wrote %d characters to %s" % (len(line), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
