#!/usr/bin/env python3
"""Bounty entry: "The Funniest One-Line Late Excuse" (make.fun).

The deliverable is a single fixed sentence. This program just stamps
that sentence, plus a trailing newline, into the file the grader
reads. Nothing here depends on the clock, the network, randomness,
or environment variables, so two runs always agree byte for byte.
"""

import os
from pathlib import Path

# The excuse itself (135 characters, one sentence).
# The joke works in three beats: "ready at 7:40" clears the speaker,
# the 82-year-old grandmother flashing a fresh tattoo on a video call
# is the odd picture, and the bingo-friend guessing game is the part
# that actually swallowed the morning. It ends flat, with no wink.
EXCUSE = (
    "I was ready at 7:40, but my 82-year-old grandmother "
    "video-called to show her new tattoo and made me guess "
    "which bingo friend dared her."
)

# Where the sentence lands: the grading mount first, then a local
# output folder next to wherever the script is invoked from.
DESTINATIONS = [
    Path("/output/entry.txt"),
    Path.cwd() / "output" / "entry.txt",
]


# Bounty gate: one English sentence, 1-160 characters. These bounds
# are checked at startup so a future text tweak that breaks the rules
# fails here instead of silently at grading time.
MIN_LENGTH = 1
MAX_LENGTH = 160


def validate(sentence):
    """Raise SystemExit if the sentence leaves the bounty gate."""
    if not MIN_LENGTH <= len(sentence) <= MAX_LENGTH:
        raise SystemExit(
            f"excuse is {len(sentence)} chars; gate is "
            f"{MIN_LENGTH}-{MAX_LENGTH}"
        )
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise SystemExit("excuse must be exactly one sentence")


def stamp(target):
    """Create parent folders and write EXCUSE + newline to target."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8", newline="\n")
    os.chmod(target, 0o644)


def main():
    validate(EXCUSE)
    delivered = []
    for target in DESTINATIONS:
        try:
            stamp(target)
        except OSError:
            # One unwritable destination is fine as long as the
            # other one takes the file.
            continue
        delivered.append(target)
        print(target)
    if not delivered:
        raise SystemExit("entry.txt could not be written anywhere")


if __name__ == "__main__":
    main()
