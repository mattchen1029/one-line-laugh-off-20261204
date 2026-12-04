#!/usr/bin/env python3
"""The One-Line Laugh-Off — make.fun entry (u-kangdanker-the-one-line-laugh-off-2ad8b2c9).

Writes a single original one-liner to entry.txt in the output directory.
Stdlib only, no network. The line is 1-200 UTF-8 characters, as the gate requires.
"""

import os
import sys

# The entry: one original funny line, written for this competition.
ONE_LINER = "I asked the AI to roast me. It printed my search history and left the room."


def resolve_output_dir(argv):
    """Pick where entry.txt goes: explicit arg, env var, /output, else cwd."""
    if len(argv) > 1 and argv[1]:
        return argv[1]
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    if os.path.isdir("/output"):
        return "/output"
    return os.getcwd()


def validate_entry(text):
    """Check the entry is one non-empty line of 1-200 chars.

    The gate rejects multi-line or out-of-range entries, so catch a bad
    line here (before writing) instead of failing at grading time.
    """
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be a non-empty, non-whitespace line")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no embedded newline")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    return text


def main(argv):
    print("[one-line-laugh-off] validating entry: single line, 1-200 chars")
    validate_entry(ONE_LINER)
    out_dir = resolve_output_dir(argv)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ONE_LINER + "\n")
    print(f"[one-line-laugh-off] wrote {len(ONE_LINER)}-char entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
