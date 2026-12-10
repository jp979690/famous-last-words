#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — entry program.

Writes one line to /output/entry.txt: the thing an AI coding agent says
in the instant before it breaks production.

The line: a breezy one-line change, tests green only on the agent's own
machine — the classic last words before a deploy goes wrong. It is funny
because it is true: every engineer has heard (or said) exactly this right
before production fell over.

Deterministic: no input, no network, same bytes on every run.
"""

import os

LINE = "Relax, I only changed one line \u2014 and the tests passed on my machine."

# The sealed scorer accepts 1 to 140 characters; guard the line at runtime.
assert 1 <= len(LINE) <= 140, "entry line must be 1-140 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
