#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth -- a make.fun entry.

Prints a single sentence: an unpopular truth, sharp and funny,
delivered deadpan. Writes the exact same bytes to entry.txt inside
MAKEFUN_OUTPUT_DIR (falling back to output/ next to this script),
so the printed text and the judged file always agree.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Nobody actually likes small talk; we just all agreed to pretend "
    "the weather is interesting so we never have to admit we have "
    "nothing to say to each other."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path(__file__).resolve().parent / "output"


def main() -> int:
    # The bounty asks for exactly one sentence: one terminal full stop.
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text = ENTRY + "\n"
    sys.stdout.write(text)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
