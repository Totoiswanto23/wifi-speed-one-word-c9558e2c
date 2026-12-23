#!/usr/bin/env python3
"""Write the one-word Wi-Fi speed entry for the make.fun bounty.

The entry is a single word for the current Wi-Fi speed, followed by a
punchy note of at most eight words and at most 100 characters, with the
whole text inside the 180-character gate.
"""

import os
import sys

# One word for the speed, then a four-word note: the download is so old
# that archaeologists had to date it.
WORD = "Fossilized"
NOTE = "archaeologists carbon-dated my download."


def build_entry() -> str:
    """Assemble and validate the entry text against every stated cap."""
    if not WORD or len(WORD.split()) != 1:
        raise ValueError("the speed word must be exactly one word")
    note_words = NOTE.split()
    if not 1 <= len(note_words) <= 8:
        raise ValueError("the note must hold between one and eight words")
    if len(NOTE) > 100:
        raise ValueError("the note must fit in 100 characters")
    entry = f"{WORD}: {NOTE}"
    if not 1 <= len(entry) <= 180:
        raise ValueError("the entry must fit the 1-180 character gate")
    if not entry.strip():
        raise ValueError("the entry must not be only white space")
    return entry


def main() -> int:
    entry = build_entry()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
