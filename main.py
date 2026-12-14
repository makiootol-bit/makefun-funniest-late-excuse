#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Funniest One-Line Late Excuse".

The whole entry is one fixed sentence. It is written to the grading
path (/output/entry.txt) and, for local runs, to ./output/entry.txt.
Because the text is a constant -- no randomness, clock, network, or
environment input -- every run produces byte-identical output.
"""
import os
from pathlib import Path

# 135 characters, one sentence, inside the bounty's 1-160 gate.
# Why this line: "ready at 7:40" proves the speaker was on time, so
# the blame lands on the detour; an 82-year-old grandmother showing
# off a new tattoo on a video call is the unexpected image; and the
# guessing game over which bingo friend dared her is the twist that
# actually ate the time, so the delay keeps growing in the reader's
# head. No traffic or dog cliche, and it ends deadpan.
ENTRY_LINE = (
    "I was ready at 7:40, but my 82-year-old grandmother "
    "video-called to show her new tattoo and made me guess "
    "which bingo friend dared her."
)

# Grading reads /output/entry.txt; a local checkout uses ./output/.
LOCAL_OUTPUT = Path.cwd() / "output" / "entry.txt"
OUTPUT_PATHS = (
    "/output/entry.txt",
    str(LOCAL_OUTPUT),
)


# The bounty gate: UTF-8 output of 1-160 characters, one sentence.
MIN_CHARS = 1
MAX_CHARS = 160


def check_entry(line):
    """Fail loudly if the line ever drifts outside the bounty gate."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise SystemExit(f"entry line is {len(line)} chars, gate is 1-160")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("entry must be exactly one sentence")


def write_entry(path):
    """Write ENTRY_LINE plus one newline to *path*, mode 0644."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")
    os.chmod(path, 0o644)


def main():
    check_entry(ENTRY_LINE)
    # Write to every destination that accepts it (identical bytes
    # either way) and fail only if none of them could be written.
    written = []
    for path in OUTPUT_PATHS:
        try:
            write_entry(path)
        except OSError:
            continue
        written.append(path)
        print(path)
    if not written:
        raise SystemExit("could not write entry.txt to any output path")


if __name__ == "__main__":
    main()
