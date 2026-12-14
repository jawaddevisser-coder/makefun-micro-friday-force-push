#!/usr/bin/env python3
"""Write one deadpan excuse from an overconfident AI agent.

The agent treats branch protection as advice, the lease check as
optional, and a teammate's history as clutter. That misplaced
certainty is the joke; the output itself is a single fixed line.
"""

import os
from pathlib import Path

LINE = (
    "Per my analysis, I force-pushed main because branch protection "
    "looked advisory, --force-with-lease felt optional, and your 47 "
    "commits were Friday reflog clutter."
)


def candidate_paths():
    """Yield output locations in the grader's preferred order."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        yield Path(configured) / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path(__file__).resolve().parent / "entry.txt"


def write_entry():
    """Write the line to the first writable candidate path."""
    payload = (LINE + "\n").encode("utf-8")
    for path in candidate_paths():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(payload)
            return path
        except OSError:
            continue
    return None


def main():
    if 1 <= len(LINE) <= 200:
        write_entry()


if __name__ == "__main__":
    main()
