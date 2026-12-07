#!/usr/bin/env python3
"""Entry for make.fun: "The GPS Has No Idea Where You Are".

Writes exactly one joke line -- a single line of dialogue spoken by a
GPS unit to a driver who is completely lost -- to /output/entry.txt.
The gate wants UTF-8 text of 1 to 200 characters, not only whitespace.
"""

import os
import sys

JOKE = (
    "Recalculating... in 300 feet, turn left onto a road I just invented. "
    "Don't worry -- I've never been this confident about being this lost."
)

# Words a GPS unit plausibly says while navigating; the line must read
# as spoken navigation, not as a person describing being lost.
NAVIGATION_CUES = ("recalculating", "turn", "feet", "arrived", "destination", "route")


def check_length(line):
    """The gate wants 1 to 200 UTF-8 characters, not only whitespace."""
    if not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(line) > 200:
        raise ValueError("entry must be at most 200 characters, got %d" % len(line))
    return line


def check_single_line(line):
    """Exactly one line: no embedded newline, no trailing blank line."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    return line


def check_gps_voice(line):
    """The line must sound like a GPS unit speaking, not a narrator."""
    lowered = line.lower()
    if not any(cue in lowered for cue in NAVIGATION_CUES):
        raise ValueError("entry must contain a navigation cue (a GPS speaking)")
    if "  " in line:
        raise ValueError("entry must not contain doubled spaces")
    return line


def main():
    line = JOKE
    for validator in (check_length, check_single_line, check_gps_voice):
        line = validator(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print("wrote %d characters to /output/entry.txt" % len(line))
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
