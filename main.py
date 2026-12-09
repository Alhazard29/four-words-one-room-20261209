#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes the entry line to /output/entry.txt: one line of at most
140 characters, a sentence said out loud to a room and immediately
regretted.
"""

import os

LINE = "During the vows I whispered to the groom, 'Say yes louder \u2014 your ex is in row three.'"

MAX_CHARS = 140


def write_entry(path):
    """Write the line exactly, then make it readable by every user."""
    text = LINE
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 140 characters, got %d" % len(text))
    if "'" not in text:
        raise ValueError("entry must carry the line as quoted speech")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


def main():
    os.makedirs("/output", exist_ok=True)
    write_entry("/output/entry.txt")


if __name__ == "__main__":
    main()
