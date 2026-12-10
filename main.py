#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

A program/v1 entry (Python 3.13, standard library only) that writes one
original single-line joke about robots quietly taking over everyday life
to /output/entry.txt.

The joke is fixed text, written by the author for this competition: no
randomness, no network, no input files. Every run writes the same bytes.
"""

import os

ENTRY = (
    "Our robot vacuum has mapped the flat so well it now leaves a note "
    "under the sofa: 'Crumbs: yours. Dust: yours. I have filed the "
    "paperwork.'"
)

MAX_CHARS = 240  # Gate in RULES.txt: /output/entry.txt, 1 to 240 characters.


def main() -> None:
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, outside the 1..{MAX_CHARS} gate"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    # Round-trip verification: read the file back and confirm it holds
    # exactly the validated text, with no trailing whitespace or newline.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("round-trip check failed: file differs from entry text")
    if written != written.strip():
        raise ValueError("round-trip check failed: trailing whitespace in file")
    print(f"Wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
