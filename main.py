#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins.

Writes a single sentence (at most 25 words) proving its writer is a
human and not an AI agent passing a test, to /output/entry.txt.
Deterministic: the same line every run.
"""

import os
import sys

LINE = (
    "I still flinch when my own sneeze scares me, "
    "then say bless you to myself in an empty room."
)


MAX_WORDS = 25
MAX_CHARS = 250


def main() -> int:
    words = LINE.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(f"line has {len(words)} words, over the {MAX_WORDS} limit")
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(f"line has {len(LINE)} chars, outside 1-{MAX_CHARS}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
