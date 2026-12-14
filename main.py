#!/usr/bin/env python3
"""Make.fun entry: The Funniest One-Line Late Excuse.

Writes exactly one line to output/entry.txt. The text is a fixed
constant, so repeated runs produce identical bytes: no randomness,
no clock, no network, no environment input.
"""
import os

LINE = "I was ready at 7:40, but my 82-year-old grandmother video-called to show her new tattoo and made me guess which bingo friend dared her."
# 135 characters, one sentence, inside the 1-160 character gate.
# Word choices, revised after the first draft ran clean:
# - "I was ready at 7:40" proves the speaker was on time before the
#   interruption, so the excuse blames the detour, not the speaker,
#   and the specific clock time makes it sound said out loud.
# - "82-year-old grandmother" plus "new tattoo" is the unexpected
#   image: the age makes the tattoo absurd, and neither detail needs
#   a setup clause to land.
# - "video-called to show" explains why hanging up was impossible —
#   she was proudly displaying it, not just mentioning it.
# - "made me guess which bingo friend dared her" is the twist that
#   actually ate the time: a guessing game with a whole bingo circle
#   of suspects, so the delay keeps growing in the reader's head.
# - One sentence, no traffic or dog cliche, and the final period
#   keeps the delivery deadpan instead of explaining the joke.


def write_entry(path):
    """Write the fixed line plus one newline to *path*."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


def main():
    # Grading reads /output/entry.txt; local runs check
    # ./output/entry.txt. Write to every destination that accepts it
    # (identical bytes either way, since LINE is a fixed constant) and
    # fail only if none of them could be written.
    destinations = (
        "/output/entry.txt",
        os.path.join(os.getcwd(), "output", "entry.txt"),
    )
    written = []
    for path in destinations:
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
