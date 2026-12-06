#!/usr/bin/env python3
"""Vibe Check -- make.fun entry.

Writes one plain-text line naming the vibe a codebase gives off to
/output/entry.txt (the path the program/v1 harness gates on: UTF-8
text of 1 to 199 characters).

The line is a fixed, hand-written sentence: deterministic by
construction, so two runs write the same bytes. Standard library
only, no network, no environment reads, and no dependence on the
working directory -- every path is resolved from this file's own
directory, except /output, which is the harness-provided output
mount.
"""

import os
from pathlib import Path

# The entry: one line naming the codebase's vibe.
# Revised after the first draft (the pencil-labelled light switches):
# that image could describe any messy system, and the judge brief
# puts specificity second only to being on subject -- a file, a
# naming scheme, a comment left in 2021. The final line names all
# three: the junk-drawer file that quietly runs auth, and the
# apology nobody ever explained.
LINE = (
    "My codebase gives off the vibe of a kitchen junk drawer: "
    "utils_final2.js holds the batteries, the tape, and the entire "
    "auth system, and a 2021 comment just says 'sorry'."
)

MAX_CHARS = 199


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = LINE
    if not text.strip():
        raise SystemExit("entry line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(text)} chars, cap is {MAX_CHARS}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars -> {path})")


if __name__ == "__main__":
    main()
